import math

import numpy as np

from hexapod_perception.terrain_features import TerrainConfig, level_rotation, terrain_features

CFG = TerrainConfig()
IDENTITY = (np.eye(3), np.zeros(3))


def ground(slope_deg=0.0, roll_deg=0.0, n=20000, seed=0, bump=None):
    rng = np.random.default_rng(seed)
    x = rng.uniform(0.1, 0.9, n)
    y = rng.uniform(-0.3, 0.3, n)
    z = -0.15 + x * math.tan(math.radians(slope_deg)) + y * math.tan(math.radians(roll_deg))
    if bump is not None:
        x0, h = bump
        z = z + np.where(x > x0, h, 0.0)
    return np.column_stack((x, y, z))


def test_flat():
    f = terrain_features(ground(), IDENTITY, 0.0, 0.0, CFG)
    assert f["valid"]
    assert abs(f["slope_pitch_rad"]) < 1e-3 and abs(f["slope_roll_rad"]) < 1e-3
    assert f["roughness_m"] < 1e-3


def test_slope_and_roll():
    f = terrain_features(ground(15.0, -5.0), IDENTITY, 0.0, 0.0, CFG)
    assert abs(math.degrees(f["slope_pitch_rad"]) - 15.0) < 0.2
    assert abs(math.degrees(f["slope_roll_rad"]) + 5.0) < 0.2


def test_body_tilt_removed():
    # body pitched nose-up by 10 deg on a 10 deg ramp: the camera sees the ground level
    pitch = -math.radians(10.0)
    world = ground(10.0)
    body = world @ level_rotation(0.0, pitch)   # inverse rotation (orthonormal): world -> body
    f = terrain_features(body, IDENTITY, 0.0, pitch, CFG)
    assert abs(math.degrees(f["slope_pitch_rad"]) - 10.0) < 0.3


def test_step_height():
    f = terrain_features(ground(bump=(0.6, 0.03)), IDENTITY, 0.0, 0.0, CFG)
    assert f["valid"]
    assert 0.02 < f["max_step_height_m"] < 0.04
    flat = terrain_features(ground(), IDENTITY, 0.0, 0.0, CFG)
    assert flat["max_step_height_m"] < 0.005


def test_empty_cloud():
    f = terrain_features(np.zeros((0, 3)), IDENTITY, 0.0, 0.0, CFG)
    assert not f["valid"]
