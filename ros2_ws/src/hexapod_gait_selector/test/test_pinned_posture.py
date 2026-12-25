import numpy as np
import pytest

from hexapod_gait_selector.action_space import GAITS, candidate_grid
from hexapod_gait_selector.bandit import CONTEXT_KEYS, KernelBanditModel, set_grid


def _model():
    rng = np.random.default_rng(0)
    grid = candidate_grid()
    acts = [grid[i] for i in rng.integers(0, len(grid), 200)]
    return KernelBanditModel.fit(rng.random((200, 4)), acts, rng.random(200))


def test_pinned_posture_is_what_every_gait_gets_and_zero_restores_the_grid():
    model, features = _model(), dict.fromkeys(CONTEXT_KEYS, 0.01)
    before = model.select(features)
    set_grid(model, 0.100, 0.030, 1.0)
    for gait, action in model.select(features)["per_gait"].items():
        assert (action["stance_m"], action["step_m"], action["speed_frac"]) == (0.100, 0.030, 1.0), gait
    set_grid(model, step_m=0.030)
    assert all(len(model._grid_a[g]) > 1 and {a["step_m"] for a in model._grid_actions[g]} == {0.030} for g in GAITS)
    set_grid(model)
    assert model.select(features) == before


def test_unreachable_pin_is_refused():
    with pytest.raises(ValueError):
        set_grid(_model(), step_m=0.060)
