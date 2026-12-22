"""Foothold adaptation with a simple world: the body at a fixed height, feet delayed by 60 ms."""
from collections import deque

import numpy as np

from hexapod_locomotion.foothold import MAX_DOWN, FootholdAdapter
from hexapod_locomotion.trajectory import vector_foot_trajectory

LEGS = ("a", "b", "c", "d", "e", "f")
OFFSETS = dict(zip(LEGS, (0.0, 0.5, 0.0, 0.5, 0.0, 0.5)))
DT, CYCLE, DUTY, STRIDE, LIFT = 0.02, 1.25, 0.5, 0.09, 0.035


def walk(ground, seconds=8.0, adapt=True, fresh=True, drain=False, sense=0.0):
    """ground(leg, t) = height of the ground under that foot; sense = height above the ground at which a
    foot reports contact (< 0: only when pressed in). Returns the adapter and foot heights."""
    fh = FootholdAdapter(LEGS)
    delay = {leg: deque([0.0] * 3, maxlen=3) for leg in LEGS}
    log = {leg: [] for leg in LEGS}
    v = np.array((STRIDE / (DUTY * CYCLE), 0.0))
    phase = 0.0
    for k in range(int(seconds / DT)):
        t = k * DT
        fh.set_contacts([delay[leg][0] <= ground(leg, t) + sense + 1e-4 for leg in LEGS], fresh)
        for leg in LEGS:
            ph = (phase + OFFSETS[leg]) % 1.0
            plan = vector_foot_trajectory(ph, (STRIDE, 0.0), LIFT, DUTY, "matched_flat")
            foot = fh.apply(leg, ph, DUTY, plan, v, DT, 0.05, DUTY * CYCLE) if adapt else plan
            delay[leg].append(foot[2])
            log[leg].append((t, ph, *foot))
        if drain:
            fh.end_tick(DT, [leg for leg in LEGS if not fh.was_swing[leg]])
        else:
            fh.time += DT
        phase += DT / CYCLE
    return fh, {leg: np.array(v) for leg, v in log.items()}


def test_flat_ground_is_almost_the_blind_gait():
    _, a = walk(lambda leg, t: 0.0)
    _, b = walk(lambda leg, t: 0.0, adapt=False)
    for leg in LEGS:
        assert np.abs(a[leg][100:, 4] - b[leg][100:, 4]).max() < 0.004
        assert np.abs(a[leg][100:, 2] - b[leg][100:, 2]).max() < 0.012


def test_foot_stays_on_a_block():
    """Leg a steps on a 20 mm block from t = 3 s on: its stance height becomes the block's."""
    fh, log = walk(lambda leg, t: 0.020 if leg == "a" and t > 3.0 else 0.0)
    late = log["a"][-int(2 * CYCLE / DT):]
    stance = late[(late[:, 1] > 0.1) & (late[:, 1] < 0.45)]
    assert fh.early > 0
    assert np.abs(stance[:, 4] - 0.020).max() < 0.006
    other = log["b"][-int(2 * CYCLE / DT):]
    assert np.abs(other[(other[:, 1] > 0.1) & (other[:, 1] < 0.45)][:, 4]).max() < 0.004


def test_foot_reaches_into_a_hole_but_not_further_than_allowed():
    fh, log = walk(lambda leg, t: -0.012 if leg == "a" and t > 3.0 else 0.0)
    late = log["a"][-int(2 * CYCLE / DT):]
    stance = late[(late[:, 1] > 0.3) & (late[:, 1] < 0.45)]
    assert np.abs(stance[:, 4] + 0.012).max() < 0.007
    _, log = walk(lambda leg, t: -0.5 if leg == "a" and t > 3.0 else 0.0)
    assert log["a"][:, 4].min() >= -MAX_DOWN - 1e-6


def test_no_foot_jumps():
    _, log = walk(lambda leg, t: 0.025 if leg in "ace" and t > 3.0 else 0.0, drain=True)
    for leg in LEGS:
        assert np.abs(np.diff(log[leg][:, 2:5], axis=0)).max() < 0.013   # 0.65 m/s


def test_body_follows_a_higher_floor():
    """All feet on a 25 mm higher floor: the mean offset drains, i.e. the body rises."""
    fh, _ = walk(lambda leg, t: 0.0, drain=True)
    for leg in LEGS:
        fh.offset[leg] = np.array((0.0, 0.0, 0.025))
        fh.landed[leg] = True
    for _ in range(200):
        fh.end_tick(DT, LEGS)
    assert max(abs(fh.offset[leg][2]) for leg in LEGS) < 0.001


def test_lost_sensor_falls_back_to_the_blind_gait():
    _, a = walk(lambda leg, t: 0.0, fresh=False)
    _, b = walk(lambda leg, t: 0.0, adapt=False)
    for leg in LEGS:
        assert np.allclose(a[leg][:, 2:], b[leg][:, 2:], atol=1e-9)


def test_flat_ground_with_unloaded_or_early_feet_stays_flat():
    """P5 (22 Dec 2026): with 4-5 feet down a new foot carries no load and reports contact only once
    pressed in, or a sagging foot touches a few mm early. Both are the planned ground: no foot may
    keep an offset, and the body must not drift."""
    for sense in (-0.004, 0.005):
        fh, log = walk(lambda leg, t: 0.0, drain=True, sense=sense)
        _, blind = walk(lambda leg, t: 0.0, adapt=False)
        for leg in LEGS:
            err = np.abs(log[leg][100:, 4] - blind[leg][100:, 4])
            phase = log[leg][100:, 1]
            stance = phase < DUTY
            assert err[stance].max() <= 0.008 + 1e-6, (sense, leg)          # a short reach, no deeper
            assert err[(phase > 0.4) & (phase < 0.5)].max() < 0.002, (sense, leg)   # nothing kept
        assert fh.early == 0


def test_drop_then_keep_walking():
    """planner.py drops a leg's adaptation when its target is out of reach; the next tick must work."""
    fh = FootholdAdapter(LEGS)
    fh.set_contacts([True] * 6)
    for leg in LEGS:
        fh.apply(leg, 0.2, DUTY, np.zeros(3), np.array((0.1, 0.0)), DT, 0.05, DUTY * CYCLE)
    fh.drop("a")
    fh.end_tick(DT, LEGS)
    foot = fh.apply("a", 0.22, DUTY, np.zeros(3), np.array((0.1, 0.0)), DT, 0.05, DUTY * CYCLE)
    assert np.all(np.isfinite(foot))
