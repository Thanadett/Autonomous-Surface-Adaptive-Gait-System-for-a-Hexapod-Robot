"""Contextual bandit: reward model + pessimistic action choice (AI pipeline, 18 Dec 2026).

One trial = one sample (context, action, reward): the context is what the robot senses
standing at the start (terrain features from the depth camera), the action is chosen
once, the reward is measured over the course (reward.py). This is the offline
contextual-bandit form of the plan (2026-12-01_ai_requirements.md): it is trained on
logged trials only, so the choice is pessimistic - each candidate action is scored by
mean - kappa * std of a bootstrap ensemble, which keeps the policy away from actions
the data does not cover (the usual offline-RL failure).

Model: per gait, ridge regression on quadratic features of
  z = [context (scaled), continuous action (scaled to [-1, 1])]
i.e. reward ~ w . [1, z, z_i z_j]. Small, interpretable, numpy-only (runs in well under
1 ms on the RPi 5, no ONNX runtime needed); B bootstrap members give the spread.

Context (CONTEXT_KEYS): slope pitch / roll (rad), roughness (m), max step height (m) -
the terrain half of TerrainFeatures. The camera cannot see friction, so friction
differences end up as reward noise the pessimistic choice has to cover.
"""
from __future__ import annotations

import json
import math

import numpy as np

from .action_space import BOUNDS, GAIT_CONFIG, GAIT_KEY, GAITS, candidate_grid, in_bounds, max_step_at, normalise_action

CONTEXT_KEYS = ("slope_pitch_rad", "slope_roll_rad", "roughness_m", "max_step_height_m")
CONTEXT_SCALE = np.array((0.6, 0.35, 0.015, 0.04))    # ~ the largest values the training terrains produce (ramps to 50 deg)
FORMAT_VERSION = 2       # 2: + training points per gait (support penalty)
SUPPORT_RADIUS = 0.35    # scaled units: ~9 mm of body / step height, ~12 % of speed, ~5 deg of slope
SUPPORT_WEIGHT = 0.5     # reward units per scaled unit beyond SUPPORT_RADIUS


def context_vector(features: dict, scale=CONTEXT_SCALE) -> np.ndarray:
    """Scaled context; slope roll as |roll| (the robot is symmetric left/right)."""
    raw = np.array([float(features.get(k, math.nan)) for k in CONTEXT_KEYS])
    raw[1] = abs(raw[1])
    return raw / np.asarray(scale, float)


def set_grid(model, stance_m: float = 0.0, step_m: float = 0.0, speed_frac: float = 0.0) -> None:
    """The actions `model` chooses among. A value > 0 pins that part of the posture for every gait
    (P4c, 24 Dec 2026: in P4b the model's low steps and moving body height, not the number of gait
    switches, went with its high slip); all 0 = the full grid."""
    pins = {k: v for k, v in (("stance_m", stance_m), ("step_m", step_m), ("speed_frac", speed_frac)) if v > 0.0}
    actions, seen = [], set()
    for a in candidate_grid():
        a = dict(a, **pins); key = tuple(a.values())
        if key not in seen and in_bounds(a) and a["step_m"] <= max_step_at(a["stance_m"]) + 1e-9:
            seen.add(key); actions.append(a)
    if not actions:
        raise ValueError(f"no reachable action with {pins}")
    model._grid_actions = {g: [a for a in actions if a["gait"] == g] for g in GAITS}
    model._grid_a = {g: np.array([normalise_action(a) for a in model._grid_actions[g]]) for g in GAITS}


def design(z: np.ndarray) -> np.ndarray:
    """[1, z, upper triangle of z z^T] for each row of z (n, d) -> (n, 1 + d + d(d+1)/2)."""
    z = np.atleast_2d(z)
    n, d = z.shape
    iu = np.triu_indices(d)
    quad = (z[:, :, None] * z[:, None, :])[:, iu[0], iu[1]]
    return np.hstack((np.ones((n, 1)), z, quad))


class BanditModel:
    def __init__(self, members: dict[str, np.ndarray], meta: dict, points: dict[str, np.ndarray] | None = None) -> None:
        self.members = members      # gait -> (B, p) weights
        self.points = points or {}  # gait -> (n, d) training z = [context, action] (scaled)
        self.meta = meta
        self.support_radius = float(meta.get("support_radius", SUPPORT_RADIUS))
        self.support_weight = float(meta.get("support_weight", SUPPORT_WEIGHT))
        self.kappa = float(meta.get("kappa", 1.0))
        self.scale = np.array(meta.get("context_scale", CONTEXT_SCALE), float)   # as trained
        set_grid(self)

    # -- training -----------------------------------------------------------
    @classmethod
    def fit(cls, contexts: np.ndarray, actions: list[dict], rewards: np.ndarray, *, ridge: float = 1.0,
            n_members: int = 20, kappa: float = 1.0, seed: int = 0, meta: dict | None = None) -> "BanditModel":
        rng = np.random.default_rng(seed)
        contexts, rewards = np.asarray(contexts, float), np.asarray(rewards, float)
        members, counts, points = {}, {}, {}
        for gait in GAITS:
            idx = np.array([i for i, a in enumerate(actions) if a["gait"] == gait and np.isfinite(rewards[i])
                            and np.all(np.isfinite(contexts[i]))], dtype=int)
            counts[gait] = int(idx.size)
            if idx.size == 0:
                members[gait] = np.zeros((0, 0))
                continue
            z = np.hstack((contexts[idx], np.array([normalise_action(actions[i]) for i in idx])))
            points[gait] = z
            X, y = design(z), rewards[idx]
            p = X.shape[1]
            penalty = ridge * np.eye(p)
            penalty[0, 0] = 0.0            # intercept not shrunk
            weights = []
            for _ in range(n_members):
                boot = rng.integers(0, len(y), len(y))
                Xb, yb = X[boot], y[boot]
                weights.append(np.linalg.solve(Xb.T @ Xb + penalty, Xb.T @ yb))
            members[gait] = np.array(weights)
        info = dict(meta or {}, gait_config=GAIT_CONFIG, gait_key=GAIT_KEY, ridge=ridge, n_members=n_members, kappa=kappa, seed=seed, samples_per_gait=counts,
                    context_keys=list(CONTEXT_KEYS), context_scale=CONTEXT_SCALE.tolist(),
                    bounds={"stance_m": BOUNDS.stance_m, "step_m": BOUNDS.step_m, "speed_frac": BOUNDS.speed_frac},
                    support_radius=SUPPORT_RADIUS, support_weight=SUPPORT_WEIGHT,
                    format_version=FORMAT_VERSION)
        return cls(members, info, points)

    # -- inference ------------------------------------------------------------
    def predict(self, context: np.ndarray, gait: str, actions_norm: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        """Mean and std over the ensemble of the predicted reward of each action (rows)."""
        w = self.members.get(gait)
        if w is None or w.size == 0:
            n = len(actions_norm)
            return np.full(n, -np.inf), np.full(n, np.inf)
        z = np.hstack((np.repeat(np.atleast_2d(context), len(actions_norm), axis=0), actions_norm))
        pred = design(z) @ w.T              # (n, B)
        return pred.mean(axis=1), pred.std(axis=1)

    def support_penalty(self, context: np.ndarray, gait: str, actions_norm: np.ndarray) -> np.ndarray:
        """Offline-RL guard against extrapolation: the bootstrap spread of a ridge model stays
        small far from the data (18 Dec 2026: the first model chose body 135 mm for Tripod on
        every terrain from 7 Tripod trials >= 123 mm). Penalise each candidate by its distance
        to the nearest training trial of the same gait beyond SUPPORT_RADIUS."""
        pts = self.points.get(gait)
        if pts is None or len(pts) == 0 or self.support_weight <= 0:
            return np.zeros(len(actions_norm))
        z = np.hstack((np.repeat(np.atleast_2d(context), len(actions_norm), axis=0), actions_norm))
        d = np.sqrt(((z[:, None, :] - pts[None, :, :]) ** 2).sum(axis=2)).min(axis=1)
        return self.support_weight * np.maximum(0.0, d - self.support_radius)

    def best_per_gait(self, features: dict) -> dict[str, dict]:
        """For each gait the grid action with the highest lower bound mean - kappa * std."""
        x = context_vector(features, self.scale)
        out = {}
        for gait in GAITS:
            mean, std = self.predict(x, gait, self._grid_a[gait])
            score = mean - self.kappa * std - self.support_penalty(x, gait, self._grid_a[gait])
            i = int(np.argmax(score))
            out[gait] = dict(self._grid_actions[gait][i], score=float(score[i]), mean=float(mean[i]),
                             std=float(std[i]))
        return out

    def select(self, features: dict, temperature: float | None = None) -> dict:
        """Best action overall + softmax 'probabilities' over the gaits' best scores.

        temperature (reward units): the model's own (meta "temperature") unless given; the
        kernel model uses 0.02 - with 0.05 its typical 0.03-0.1 margins between gaits gave a
        confidence of only 0.55-0.6, under the selector's 0.7 switching threshold, so the AI
        never switched gait mid-walk (ai_eval round 2: 0 switches)."""
        if temperature is None:
            temperature = float(self.meta.get("temperature", 0.05))
        best = self.best_per_gait(features)
        scores = np.array([best[g]["score"] for g in GAITS])
        finite = np.isfinite(scores)
        probs = np.zeros(3)
        if finite.any():
            s = np.where(finite, scores, -np.inf)
            e = np.exp((s - s[finite].max()) / temperature)
            probs = e / e.sum()
        gait = GAITS[int(np.argmax(np.where(finite, scores, -np.inf)))]
        return {"gait": gait, "action": best[gait], "per_gait": best, "probabilities": probs.tolist(),
                "confidence": float(probs.max())}

    # -- persistence ------------------------------------------------------------
    def save(self, path: str) -> None:
        arrays = {f"w_{g}": self.members[g] for g in GAITS}
        arrays.update({f"z_{g}": self.points[g] for g in GAITS if g in self.points})
        np.savez(path, meta=np.array(json.dumps(self.meta)), **arrays)

    @classmethod
    def load(cls, path: str) -> "BanditModel":
        data = np.load(path, allow_pickle=False)
        meta = json.loads(str(data["meta"]))
        trained_with = meta.get("gait_key", "0.95,1.3,2.4,0.05,0.1")   # models before 19 Dec 2026: gait.yaml
        if trained_with != GAIT_KEY:
            raise ValueError(f"model trained with {meta.get('gait_config', 'gait.yaml')}, "
                             f"this robot walks with {GAIT_CONFIG}")
        if meta.get("kind") == "kernel":
            return KernelBanditModel.from_arrays(data, meta)
        if meta.get("format_version") not in (1, FORMAT_VERSION):
            raise ValueError(f"model format {meta.get('format_version')} not in (1, {FORMAT_VERSION})")
        if meta.get("context_keys") != list(CONTEXT_KEYS):
            raise ValueError("model trained on other context features")
        points = {g: data[f"z_{g}"] for g in GAITS if f"z_{g}" in data.files}   # format 1: none
        return cls({g: data[f"w_{g}"] for g in GAITS}, meta, points)


class KernelBanditModel:
    """Kernel-regression contextual bandit (user decision 18 Dec 2026, replaces the ridge model).

    Why: one quadratic per gait over flat, ramp and rough ground could not follow rewards that
    change differently on each - on the logged trials it chose Ripple on flat ground and Tripod
    on ramps, the opposite of the data (leave-one-terrain-out gait agreement 2-3 / 15), and its
    maxima sat at the edge of the action box (body 135 / step 15 mm) where there were no trials.

    Model: for gait g, context x and action a, the predicted reward is the Nadaraya-Watson
    average of that gait's logged rewards with weights
        w_i = exp(-|x - x_i|^2 / 2 h_c^2) * exp(-|a - a_i|^2 / 2 h_a^2)
    (x scaled by CONTEXT_SCALE, a scaled to [-1, 1]) plus a weak prior pseudo-trial at the
    gait's mean reward (weight PRIOR_WEIGHT), so an empty neighbourhood falls back to the mean
    with a large spread. Spread = sqrt((weighted variance + NOISE^2) / n_eff), n_eff = (sum w)^2 /
    sum w^2. The choice is pessimistic, mean - kappa * spread, so it stays where trials exist and
    can never predict more than the trials it averages. ~1-5 ms per decision for ~300 trials.
    """

    PRIOR_WEIGHT = 0.05
    NOISE = 0.1
    # Tie-break (22 Dec 2026): with a narrow context kernel (h_c 0.06, chosen in P3) a context far from
    # every trial gets the gait's mean for every action, and argmax took the first grid point (body
    # 135 / step 15 mm on 10-40 mm rough ground, where 20 mm steps passed 10 %). TIE_WEIGHT x the
    # context-free estimate of each action is added to the score: too small to change a choice that
    # has data behind it (score differences ~0.01-0.1), it picks the action that works on average.
    TIE_WEIGHT = 0.01
    TEMPERATURE = 0.02   # softmax over the gaits' scores -> confidence (see BanditModel.select)

    def __init__(self, data: dict[str, dict], meta: dict) -> None:
        self.data = data            # gait -> {"x": (n, 4), "a": (n, 3), "y": (n,)}
        self.meta = meta
        self.kappa = float(meta.get("kappa", 1.0))
        self.h_c = float(meta.get("h_context", 0.15))
        self.h_a = float(meta.get("h_action", 0.3))
        self.scale = np.array(meta.get("context_scale", CONTEXT_SCALE), float)
        set_grid(self)

    @classmethod
    def fit(cls, contexts, actions: list[dict], rewards, *, h_context: float = 0.15, h_action: float = 0.3,
            kappa: float = 1.0, meta: dict | None = None, **_ignored) -> "KernelBanditModel":
        contexts, rewards = np.asarray(contexts, float), np.asarray(rewards, float)
        data, counts = {}, {}
        for gait in GAITS:
            idx = np.array([i for i, a in enumerate(actions) if a["gait"] == gait and np.isfinite(rewards[i])
                            and np.all(np.isfinite(contexts[i]))], dtype=int)
            counts[gait] = int(idx.size)
            data[gait] = {"x": contexts[idx].reshape(-1, len(CONTEXT_KEYS)),
                          "a": np.array([normalise_action(actions[i]) for i in idx]).reshape(-1, 3),
                          "y": rewards[idx]}
        info = dict(meta or {}, gait_config=GAIT_CONFIG, gait_key=GAIT_KEY, kind="kernel", h_context=h_context, h_action=h_action, kappa=kappa,
                    samples_per_gait=counts, context_keys=list(CONTEXT_KEYS), context_scale=CONTEXT_SCALE.tolist(),
                    bounds={"stance_m": BOUNDS.stance_m, "step_m": BOUNDS.step_m, "speed_frac": BOUNDS.speed_frac},
                    prior_weight=cls.PRIOR_WEIGHT, noise=cls.NOISE, temperature=cls.TEMPERATURE, format_version=3,
                    tie_weight=cls.TIE_WEIGHT, prior="context")
        return cls(data, info)

    def predict(self, context: np.ndarray, gait: str, actions_norm: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        d = self.data.get(gait)
        actions_norm = np.atleast_2d(actions_norm)
        n = len(actions_norm)
        if d is None or len(d["y"]) == 0:
            return np.full(n, -np.inf), np.full(n, np.inf)
        x = np.asarray(context, float).reshape(-1)
        wc = np.exp(-((d["x"] - x) ** 2).sum(axis=1) / (2.0 * self.h_c ** 2))
        wa = np.exp(-((actions_norm[:, None, :] - d["a"][None, :, :]) ** 2).sum(axis=2) / (2.0 * self.h_a ** 2))
        w = wa * wc[None, :]                                  # (n, m)
        y, w0 = d["y"], self.PRIOR_WEIGHT
        prior_y, prior_var = float(np.mean(y)), 0.0
        if self.meta.get("prior", "gait") == "context":
            # Hierarchical prior (22 Dec 2026): an action with no trials nearby gets what this gait
            # scored at this context over all actions (then the gait's overall mean and spread when
            # the context has no trials either). The gait's overall mean alone was optimistic on hard
            # ground: on 10-40 mm rough it beat every action with data there and the model chose
            # body 135 / step 15 mm, where 20 mm steps passed 10 % (P3/P4 check).
            g0, s0 = prior_y, float(np.var(y))
            cw = wc.sum() + w0
            prior_y = float((wc @ y + w0 * g0) / cw)
            prior_var = float((wc @ (y - prior_y) ** 2 + w0 * (s0 + (g0 - prior_y) ** 2)) / cw)
        sw = w.sum(axis=1) + w0
        mean = ((w * y[None, :]).sum(axis=1) + w0 * prior_y) / sw
        var = ((w * (y[None, :] - mean[:, None]) ** 2).sum(axis=1) + w0 * (prior_var + (prior_y - mean) ** 2)) / sw
        n_eff = sw ** 2 / ((w ** 2).sum(axis=1) + w0 ** 2)
        return mean, np.sqrt((var + self.NOISE ** 2) / n_eff)

    def context_free_mean(self, gait: str, actions_norm: np.ndarray) -> np.ndarray:
        """Kernel estimate over the actions only (all contexts pooled), shrunk to the gait's mean."""
        d = self.data.get(gait)
        actions_norm = np.atleast_2d(actions_norm)
        if d is None or len(d["y"]) == 0:
            return np.zeros(len(actions_norm))
        wa = np.exp(-((actions_norm[:, None, :] - d["a"][None, :, :]) ** 2).sum(axis=2) / (2.0 * self.h_a ** 2))
        return (wa @ d["y"] + self.PRIOR_WEIGHT * float(np.mean(d["y"]))) / (wa.sum(axis=1) + self.PRIOR_WEIGHT)

    def best_per_gait(self, features: dict) -> dict[str, dict]:
        x = context_vector(features, self.scale)
        out = {}
        tie = float(self.meta.get("tie_weight", 0.0))   # models trained before 22 Dec 2026: no tie-break
        for gait in GAITS:
            mean, std = self.predict(x, gait, self._grid_a[gait])
            score = mean - self.kappa * std
            pick = score + tie * self.context_free_mean(gait, self._grid_a[gait]) if tie > 0.0 else score
            i = int(np.argmax(pick))   # the gaits are compared on score alone
            out[gait] = dict(self._grid_actions[gait][i], score=float(score[i]), mean=float(mean[i]),
                             std=float(std[i]))
        return out

    select = BanditModel.select

    def save(self, path: str) -> None:
        arrays = {}
        for g in GAITS:
            for key in ("x", "a", "y"):
                arrays[f"{key}_{g}"] = self.data[g][key]
        np.savez(path, meta=np.array(json.dumps(self.meta)), **arrays)

    @classmethod
    def from_arrays(cls, data, meta: dict) -> "KernelBanditModel":
        if meta.get("context_keys") != list(CONTEXT_KEYS):
            raise ValueError("model trained on other context features")
        return cls({g: {k: data[f"{k}_{g}"] for k in ("x", "a", "y")} for g in GAITS}, meta)
