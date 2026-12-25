"""AUTO decision node: /terrain_features -> model or rules -> safety filter -> /gait_selection.

model_path = ''          rule-based gait only (stance / step / speed left NaN: locomotion keeps
                         the operator's values) - the permanent fallback and baseline.
model_path = <file.npz>  contextual-bandit model (bandit.py, trained by
                         hexapod_evaluation's ai_train): gait AND body height, step height,
                         speed cap. Its softmax over the gaits' scores is the confidence the
                         safety filter gates on (hysteresis, dwell time, staleness, tilt).

The continuous action follows the gait the filter commits to (the model's best action
for that gait) and is re-chosen at most every action_hold_s unless the gait changes, so
noisy features do not make the body bob. ~/reset (std_srvs/Trigger) forgets the filter
state: the next valid feature message starts fresh (a new trial / a new run).

Latency: one model call per feature message (10 Hz); inference_ms is reported in every
message (numpy, ~0.3 ms on a laptop).
"""
from __future__ import annotations

import math
import time

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_srvs.srv import Trigger

from hexapod_interfaces.msg import GaitSelection, TerrainFeatures

from .action_space import GAITS, speed_m_s, top_speed
from .rule_based import CONSERVATIVE_GAIT, select_gait, select_tripod_first
from .safety_filter import RuleBasedFallbackInputs, SafetyFilter, SafetyFilterConfig

GAIT_CODES = {"tripod": GaitSelection.TRIPOD, "ripple": GaitSelection.RIPPLE, "wave": GaitSelection.WAVE}
# Posture the speed cap of the invalid-features fallback is computed at (the nominal one); the
# body and step height themselves are left alone.
FALLBACK_POSTURE_M = (0.100, 0.020)
FEATURE_KEYS = ("slope_pitch_rad", "slope_roll_rad", "roughness_m", "max_step_height_m")


FILTER_PARAMS = ("min_dwell_s", "confidence_threshold", "max_feature_age_s", "max_invalid_s")
PIN_PARAMS = ("pin_stance_m", "pin_step_m", "pin_speed_frac")   # > 0: fixed for every gait (bandit.set_grid)


def keep_unless_better(choice: dict, current: str | None, margin: float) -> dict:
    """The model's choice, or the current gait when the choice scores less than `margin` above it."""
    if margin <= 0.0 or current is None or choice["gait"] == current:
        return choice
    if choice["per_gait"][choice["gait"]]["score"] - choice["per_gait"][current]["score"] >= margin:
        return dict(choice, confidence=1.0)      # the margin is the test, not the softmax
    return dict(choice, gait=current, confidence=1.0)


class GaitSelectorNode(Node):
    def __init__(self) -> None:
        super().__init__("gait_selector_node")
        self.declare_parameter("min_dwell_s", 1.9)
        self.declare_parameter("confidence_threshold", 0.7)
        self.declare_parameter("max_feature_age_s", 0.5)
        self.declare_parameter("max_invalid_s", 1.0)     # camera lost this long -> conservative gait
        self.declare_parameter("fallback_speed_frac", 0.5)   # of that gait's top speed
        self.declare_parameter("model_path", "")
        self.declare_parameter("kappa", -1.0)            # < 0: the value the model was trained with
        self.declare_parameter("action_hold_s", 2.0)
        # A switch costs slip and energy the steady-state reward model does not see (P4b, P4c: slip 1.2
        # with switching, 0.7-0.8 without): leave the gait only for one predicted this much better. 0 = off.
        self.declare_parameter("switch_margin", 0.0)
        self.declare_parameter("rule_uphill_rad", 0.0)   # > 0: rule = Tripod unless the slope ahead reaches this
        self.rule_uphill = float(self.get_parameter("rule_uphill_rad").value)
        self.switch_margin = float(self.get_parameter("switch_margin").value)
        for name in PIN_PARAMS:
            self.declare_parameter(name, 0.0)
        self.pins = {name: float(self.get_parameter(name).value) for name in PIN_PARAMS}

        self.config = SafetyFilterConfig(
            confidence_threshold=float(self.get_parameter("confidence_threshold").value),
            min_dwell_s=float(self.get_parameter("min_dwell_s").value),
            max_feature_age_s=float(self.get_parameter("max_feature_age_s").value),
            max_invalid_s=float(self.get_parameter("max_invalid_s").value),
        )
        self.fallback_speed_frac = float(self.get_parameter("fallback_speed_frac").value)
        self.invalid_since = None      # first invalid message while there is no filter state yet
        self.last_reason = ""
        self.filter: SafetyFilter | None = None
        self.action_hold = float(self.get_parameter("action_hold_s").value)
        self.model = None
        self.model_version = "rule_based_v0"
        path = str(self.get_parameter("model_path").value)
        if path:
            from .bandit import BanditModel, set_grid
            self.model = BanditModel.load(path)
            set_grid(self.model, *self.pins.values())
            kappa = float(self.get_parameter("kappa").value)
            if kappa >= 0.0:
                self.model.kappa = kappa
            self.model_version = f"bandit:{path.rsplit('/', 1)[-1]}:{self.model.meta.get('trained', '?')}"
        self.add_on_set_parameters_callback(self.on_parameters)
        self.held_action: dict | None = None
        self.held_since = None
        self.last_update_time = None

        self.publisher = self.create_publisher(GaitSelection, "/gait_selection", 10)
        self.create_subscription(TerrainFeatures, "/terrain_features", self.on_terrain_features, 10)
        self.create_service(Trigger, "~/reset", self.on_reset)
        self.get_logger().info(f"gait_selector_node started: {self.model_version}"
                               + (f", kappa {self.model.kappa:g}" if self.model else ""))

    def on_parameters(self, params):
        """model_path / kappa can be changed at run time (evaluation runs switch between the
        model and the rule-based baseline without a restart). A model that fails to load
        leaves the current one in place."""
        from rcl_interfaces.msg import SetParametersResult
        for param in params:
            if param.name == "model_path":
                path = str(param.value)
                if not path:
                    self.model, self.model_version = None, "rule_based_v0"
                else:
                    from .bandit import BanditModel, set_grid
                    try:
                        model = BanditModel.load(path)
                        set_grid(model, *self.pins.values())
                    except (OSError, ValueError, KeyError) as error:
                        return SetParametersResult(successful=False, reason=str(error))
                    self.model = model
                    self.model_version = f"bandit:{path.rsplit('/', 1)[-1]}:{model.meta.get('trained', '?')}"
                self.filter, self.held_action = None, None
                self.get_logger().info(f"decision source -> {self.model_version}")
            elif param.name == "kappa" and self.model is not None and float(param.value) >= 0.0:
                self.model.kappa = float(param.value)
            elif param.name in PIN_PARAMS:
                pins = dict(self.pins, **{param.name: float(param.value)})
                if self.model is not None:
                    from .bandit import set_grid
                    try:
                        set_grid(self.model, *pins.values())
                    except ValueError as error:
                        return SetParametersResult(successful=False, reason=str(error))
                self.pins, self.held_action = pins, None
                self.get_logger().info(f"{param.name} -> {float(param.value):g}")
            elif param.name in FILTER_PARAMS:
                # safety-filter settings at run time (P4b, 22 Dec 2026): evaluation plans set them per
                # run; the filter restarts with the new values
                setattr(self.config, param.name, float(param.value))
                self.filter = None
                self.get_logger().info(f"safety filter {param.name} -> {float(param.value):g}")
            elif param.name == "rule_uphill_rad":
                self.rule_uphill, self.filter = float(param.value), None
                self.get_logger().info(f"rule_uphill_rad -> {self.rule_uphill:g}")
            elif param.name == "switch_margin":
                self.switch_margin = float(param.value)
                self.get_logger().info(f"switch_margin -> {self.switch_margin:g}")
            elif param.name == "action_hold_s":
                self.action_hold = float(param.value)
                self.get_logger().info(f"action_hold_s -> {self.action_hold:g}")
        return SetParametersResult(successful=True)

    def on_reset(self, _request, response):
        self.filter, self.held_action, self.held_since, self.last_update_time = None, None, None, None
        self.invalid_since, self.last_reason = None, ""
        response.success, response.message = True, "selector state cleared"
        return response

    def _candidate(self, message: TerrainFeatures):
        """(gait, confidence, probabilities, per-gait actions or None)."""
        if self.model is None:
            gait = select_gait(message.slope_pitch_rad, message.slope_roll_rad, message.roughness_m,
                               message.tilt_variance) if self.rule_uphill <= 0.0 else \
                select_tripod_first(message.slope_pitch_rad, message.roughness_m, self.rule_uphill)
            probs = [0.0, 0.0, 0.0]
            probs[GAITS.index(gait)] = 1.0
            # no learned confidence: a valid, fresh feature vector counts as fully confident
            return gait, 1.0 if message.valid else 0.0, probs, None
        features = {k: getattr(message, k) for k in FEATURE_KEYS}
        if not message.valid or not all(math.isfinite(v) for v in features.values()):
            return self.filter.current_gait if self.filter else "tripod", 0.0, [0.0, 0.0, 0.0], None
        choice = keep_unless_better(self.model.select(features), self.filter.current_gait if self.filter else None,
                                    self.switch_margin)
        return choice["gait"], choice["confidence"], choice["probabilities"], choice["per_gait"]

    def on_terrain_features(self, message: TerrainFeatures) -> None:
        now = self.get_clock().now()
        t0 = time.perf_counter()
        candidate, confidence, probs, per_gait = self._candidate(message)
        usable = bool(message.valid) and all(math.isfinite(getattr(message, k)) for k in FEATURE_KEYS)
        if self.filter is None:
            # start from the first valid choice: the bandit's choice is already pessimistic
            # (mean - kappa * std), and its softmax "confidence" over the gaits' scores is a
            # margin, not a probability of being right - a model whose best gaits score close
            # (P 0.51 / 0.42 / 0.07, SSM-weighted model 18 Dec 2026) never reached 0.7 and the
            # node published nothing. The threshold still gates every later switch.
            if not usable:
                # nothing measured yet to start from: wait, but not forever (no camera at all)
                if self.invalid_since is None:
                    self.invalid_since = now
                waited = (now - self.invalid_since).nanoseconds * 1e-9
                if waited < self.config.max_invalid_s:
                    return
                self.filter = SafetyFilter(self.config, initial_gait=CONSERVATIVE_GAIT)
                self.filter.invalid_s = waited
            else:
                self.filter = SafetyFilter(self.config, initial_gait=candidate)
        dt = 0.0 if self.last_update_time is None else max(0.0, (now - self.last_update_time).nanoseconds * 1e-9)
        self.last_update_time = now
        stamp = message.header.stamp
        age_s = max(0.0, (now.nanoseconds - (stamp.sec * 10**9 + stamp.nanosec)) * 1e-9)
        result = self.filter.step(
            dt=dt, candidate_gait=candidate, candidate_confidence=confidence, feature_age_s=age_s,
            tilt_variance=message.tilt_variance if math.isfinite(message.tilt_variance) else 0.0,
            rule_based_fallback=RuleBasedFallbackInputs(
                message.slope_pitch_rad, message.slope_roll_rad, message.roughness_m),
            features_valid=usable,
        )
        if result.reason != self.last_reason:
            # every change of reason goes to the log (and /rosout, so into the bags)
            # two separate calls: rclpy raises if one call site changes its severity
            text = f"decision: {result.reason} -> {result.gait}"
            if "fallback" in result.reason or "override" in result.reason:
                self.get_logger().warning(text)
            else:
                self.get_logger().info(text)
            self.last_reason = result.reason
        output = GaitSelection()
        output.header.stamp = now.to_msg()
        output.gait = GAIT_CODES[result.gait]
        output.probabilities = [float(p) for p in probs]
        output.confidence = float(confidence)
        output.model_version = self.model_version
        output.safety_override = not result.accepted_candidate
        output.source = "model" if self.model is not None else "rule_based"
        output.stance_height_m = output.step_height_m = output.speed_m_s = math.nan
        action = self._continuous(result.gait, per_gait, now)
        if action is not None:
            output.stance_height_m = float(action["stance_m"])
            output.step_height_m = float(action["step_m"])
            output.speed_m_s = float(speed_m_s(result.gait, action["stance_m"], action["step_m"], action["speed_frac"]))
        if result.reason == "invalid_features_fallback":
            output.speed_m_s = self.fallback_speed_frac * top_speed(result.gait, *FALLBACK_POSTURE_M)
        output.inference_ms = (time.perf_counter() - t0) * 1000.0
        self.publisher.publish(output)

    def _continuous(self, gait: str, per_gait: dict | None, now):
        """Model's action for the committed gait, held for action_hold_s unless the gait changes."""
        held = self.held_action
        if held is not None and held["gait"] == gait and self.held_since is not None \
                and (now - self.held_since).nanoseconds * 1e-9 < self.action_hold:
            return held
        if per_gait is None:
            return held if held is not None and held["gait"] == gait else None
        self.held_action, self.held_since = dict(per_gait[gait], gait=gait), now
        return self.held_action


def main() -> None:
    rclpy.init()
    node = GaitSelectorNode()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
