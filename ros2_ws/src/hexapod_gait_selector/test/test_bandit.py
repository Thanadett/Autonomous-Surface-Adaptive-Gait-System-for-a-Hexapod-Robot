import math

import numpy as np

from hexapod_gait_selector.action_space import BOUNDS, GAITS, in_bounds, sample_actions, top_speed
from hexapod_gait_selector.bandit import CONTEXT_SCALE, BanditModel, context_vector
from hexapod_gait_selector.reward import FALL_REWARD, reward, reward_from_row


def test_lhs_balanced_and_in_bounds():
    acts = sample_actions(12, np.random.default_rng(1))
    assert all(in_bounds(a) for a in acts)
    counts = [sum(a["gait"] == g for a in acts) for g in GAITS]
    assert max(counts) - min(counts) <= 1
    stances = sorted(a["stance_m"] for a in acts)
    # one sample per stratum
    edges = np.linspace(*BOUNDS.stance_m, 13)
    assert all(edges[i] - 1e-4 <= s <= edges[i + 1] + 1e-4 for i, s in enumerate(stances))


def test_top_speed_order():
    v = [top_speed(g, 0.10, 0.02) for g in GAITS]
    assert v[0] > v[1] > v[2] > 0
    assert top_speed("tripod", 0.10, 0.035) < top_speed("tripod", 0.10, 0.02)


def test_reward():
    assert reward(True, 0.1, 0.04, 0.1, 1.0) == FALL_REWARD
    fast = reward(False, 0.10, 0.03, 0.2, 1.0)
    slow = reward(False, 0.02, 0.04, 0.2, 1.0)
    assert fast > slow > FALL_REWARD
    # worst possible non-fall score stays above a fall
    assert reward(False, -1.0, -1.0, 9.0, 9.0) > FALL_REWARD
    row = {"fell": "False", "speed_m_s": "0.1", "nesm_p5_m": "0.04", "slip_per_m": "0.4", "cot": "2.0"}
    assert math.isclose(reward_from_row(row), (1 + 1 - 1 - 1) / 4)
    # missing CoT: the others re-weighted to the full scale
    assert math.isclose(reward(False, 0.1, 0.04, 0.0, float("nan")), (1 + 1 - 0) / 3 * 1.0)


def test_bandit_learns_context_dependent_gait():
    rng = np.random.default_rng(0)
    contexts, actions, rewards = [], [], []
    for _ in range(300):
        slope = rng.uniform(0.0, 0.35)
        a = sample_actions(1, rng)[0]
        # synthetic truth: tripod good on flat, wave good on steep slopes, slow speed better on slopes
        base = {"tripod": 0.6 - 2.5 * slope, "ripple": 0.4 - 0.8 * slope, "wave": 0.2 + 0.4 * slope}[a["gait"]]
        r = base - 0.2 * slope * a["speed_frac"] + rng.normal(0, 0.03)
        contexts.append(context_vector({"slope_pitch_rad": slope, "slope_roll_rad": 0.0, "roughness_m": 0.0,
                                        "max_step_height_m": 0.0}))
        actions.append(a)
        rewards.append(r)
    model = BanditModel.fit(np.array(contexts), actions, np.array(rewards), n_members=10)
    flat = model.select({"slope_pitch_rad": 0.0, "slope_roll_rad": 0.0, "roughness_m": 0.0, "max_step_height_m": 0.0})
    steep = model.select({"slope_pitch_rad": 0.33, "slope_roll_rad": 0.0, "roughness_m": 0.0, "max_step_height_m": 0.0})
    assert flat["gait"] == "tripod"
    assert steep["gait"] == "wave"
    assert abs(sum(flat["probabilities"]) - 1.0) < 1e-9
    assert len(CONTEXT_SCALE) == 4


def test_save_load(tmp_path):
    rng = np.random.default_rng(0)
    acts = sample_actions(30, rng)
    model = BanditModel.fit(rng.normal(size=(30, 4)), acts, rng.normal(size=30), n_members=3, meta={"trained": "x"})
    path = str(tmp_path / "m.npz")
    model.save(path)
    again = BanditModel.load(path)
    f = {"slope_pitch_rad": 0.1, "slope_roll_rad": 0.0, "roughness_m": 0.002, "max_step_height_m": 0.01}
    assert model.select(f)["action"] == again.select(f)["action"]


def test_kernel_bandit_follows_context_and_roundtrips(tmp_path):
    from hexapod_gait_selector.bandit import KernelBanditModel
    rng = np.random.default_rng(1)
    contexts, actions, rewards = [], [], []
    for _ in range(300):
        slope = rng.choice([0.0, 0.3])
        a = sample_actions(1, rng)[0]
        best = "tripod" if slope == 0.0 else "ripple"
        r = (0.3 if a["gait"] == best else 0.0) + 0.1 * a["speed_frac"] + rng.normal(0, 0.02)
        contexts.append(context_vector({"slope_pitch_rad": slope, "slope_roll_rad": 0.0,
                                        "roughness_m": 0.002, "max_step_height_m": 0.003}))
        actions.append(a)
        rewards.append(r)
    model = KernelBanditModel.fit(np.array(contexts), actions, np.array(rewards))
    flat = {"slope_pitch_rad": 0.0, "slope_roll_rad": 0.0, "roughness_m": 0.002, "max_step_height_m": 0.003}
    ramp = dict(flat, slope_pitch_rad=0.3)
    assert model.select(flat)["gait"] == "tripod"
    assert model.select(ramp)["gait"] == "ripple"
    # never predicts above what it averages
    mean, _ = model.predict(context_vector(flat), "tripod", model._grid_a["tripod"])
    assert mean.max() <= max(rewards) + 1e-9
    path = str(tmp_path / "k.npz")
    model.save(path)
    loaded = BanditModel.load(path)
    assert loaded.select(ramp)["gait"] == "ripple"


def test_gait_config_changes_the_action_space(tmp_path):
    """The long-stride gait has its own top speed and posture limit; models do not cross over."""
    import os
    import subprocess
    import sys
    code = ("from hexapod_gait_selector import action_space as a, reward as r;"
            "g = a.candidate_grid();"
            "print(round(a.top_speed('tripod', .1, .02), 3), r.V_REF, "
            "round(max(x['step_m'] for x in g if x['stance_m'] < .086), 4))")
    out = {}
    for name in ("gait.yaml", "gait_fast90.yaml"):
        run = subprocess.run([sys.executable, "-c", code], env=dict(os.environ, HEXAPOD_GAIT_CONFIG=name),
                             capture_output=True, text=True)
        if run.returncode and "PackageNotFoundError" in run.stderr:
            import pytest
            pytest.skip("workspace not sourced")
        assert run.returncode == 0, run.stderr
        out[name] = [float(v) for v in run.stdout.split()]
    assert out["gait.yaml"] == [0.1, 0.1, 0.035]
    assert out["gait_fast90.yaml"] == [0.144, 0.144, 0.030]


def test_kernel_bandit_unknown_context_picks_the_action_that_works_on_average():
    """22 Dec 2026: far from every trial all actions got the gait's mean and argmax took the first grid
    point. The tie now goes to the context-free estimate: high steps worked, so a high step is chosen."""
    from hexapod_gait_selector.bandit import KernelBanditModel
    rng = np.random.default_rng(1)
    feats, acts, rewards = [], [], []
    for _ in range(200):
        a = sample_actions(1, rng)[0]
        feats.append({"slope_pitch_rad": 0.0, "slope_roll_rad": 0.0, "roughness_m": 0.002, "max_step_height_m": 0.003})
        acts.append(a)
        rewards.append(0.5 * (a["step_m"] - BOUNDS.step_m[0]) / (BOUNDS.step_m[1] - BOUNDS.step_m[0]))
    x = np.array([context_vector(f) for f in feats])
    far = {"slope_pitch_rad": 0.5, "slope_roll_rad": 0.0, "roughness_m": 0.012, "max_step_height_m": 0.03}
    old = KernelBanditModel.fit(x, acts, np.array(rewards), h_context=0.06)
    old.meta["tie_weight"] = 0.0
    new = KernelBanditModel.fit(x, acts, np.array(rewards), h_context=0.06)
    lo, hi = BOUNDS.step_m
    for g in GAITS:
        assert old.best_per_gait(far)[g]["step_m"] < lo + 0.3 * (hi - lo)    # the old behaviour: first grid point
        assert new.best_per_gait(far)[g]["step_m"] > lo + 0.7 * (hi - lo)
        assert abs(new.best_per_gait(far)[g]["score"] - old.best_per_gait(far)[g]["score"]) < 1e-9


def test_kernel_bandit_prefers_actions_with_data_on_hard_ground():
    """22 Dec 2026: rough ground has trials only at high steps, and they score below the gait's
    overall mean. An action without trials there must not win on the prior."""
    from hexapod_gait_selector.bandit import KernelBanditModel
    rng = np.random.default_rng(2)
    flat = {"slope_pitch_rad": 0.0, "slope_roll_rad": 0.0, "roughness_m": 0.002, "max_step_height_m": 0.003}
    rough = {"slope_pitch_rad": 0.0, "slope_roll_rad": 0.0, "roughness_m": 0.009, "max_step_height_m": 0.025}
    lo, hi = BOUNDS.step_m
    feats, acts, rewards = [], [], []
    for _ in range(300):
        a = sample_actions(1, rng)[0]
        feats.append(flat); acts.append(a); rewards.append(0.3 + rng.normal(0, 0.05))
    for _ in range(60):
        a = dict(sample_actions(1, rng)[0], step_m=hi)
        feats.append(rough); acts.append(a); rewards.append(-0.2 + rng.normal(0, 0.05))
    x = np.array([context_vector(f) for f in feats])
    model = KernelBanditModel.fit(x, acts, np.array(rewards), h_context=0.06)
    for g in GAITS:
        assert model.best_per_gait(rough)[g]["step_m"] > lo + 0.5 * (hi - lo)   # within reach of the trials
