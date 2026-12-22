import math

from hexapod_evaluation import scenario as sc
from hexapod_evaluation.metrics import fall_reason, local_plane

COURSE = {"type": "course", "name": "T", "ramp_deg": 30, "ramp_mu": 0.9, "ramp_run_m": 0.6, "plateau_mu": 0.8,
          "flat1_m": 0.5, "rough": {"min_m": 0.01, "amp_m": 0.03, "seed": 41, "length_m": 0.6}, "flat2_m": 0.5}


def _quat_pitch(deg):
    h = math.radians(deg) / 2
    return (0.0, math.sin(h), 0.0, math.cos(h))


def test_course_geometry_and_fall_rule():
    piece = sc.terrain(COURSE, (0.0, 0.0), "scn_t")
    assert piece["metric_slope_deg"] == 0.0
    assert math.isclose(piece["course_length_m"], 0.6 * math.cos(math.radians(30)) + 1.6)
    slope, ground = local_plane(piece["profile"], 0.2)
    assert math.isclose(slope, 30.0)
    x_top = 0.6 * math.cos(math.radians(30))
    z_top = piece["ground_point"][2] + 0.6 * math.sin(math.radians(30))
    assert local_plane(piece["profile"], x_top + 0.3)[0] == 0.0
    # standing on the ramp pitched -30 deg, 0.1 m above it: not a fall
    z = piece["ground_point"][2] + 0.2 * math.tan(math.radians(30)) + 0.1 / math.cos(math.radians(30))
    assert fall_reason((0.2, 0.0, z), _quat_pitch(-30), 30.0, 0.06, profile=piece["profile"]) is None
    # pitched -35 deg on the level plateau is a fall (fine on the 30 deg ramp)
    assert fall_reason((x_top + 0.3, 0.0, z_top + 0.1), _quat_pitch(-35), 30.0, 0.06,
                       profile=piece["profile"]) == "pitch"
    # level on the plateau, 0.1 m above it: fine; 0.03 m: height fall
    assert fall_reason((x_top + 0.3, 0.0, z_top + 0.1), _quat_pitch(0), 30.0, 0.06, profile=piece["profile"]) is None
    assert fall_reason((x_top + 0.3, 0.0, z_top + 0.03), _quat_pitch(0), 30.0, 0.06,
                       profile=piece["profile"]) == "height"


def test_course_starting_on_a_downhill_ramp():
    c = {"type": "course", "name": "D", "end_margin_m": 0.1, "layout": [{"ramp": 0.9, "deg": -20}, {"flat": 0.8}]}
    piece = sc.terrain(c, (0.0, 0.0), "scn_d")
    assert piece["slope_deg"] == -20.0 and piece["metric_slope_deg"] == 0.0
    run = 0.9 * math.cos(math.radians(20))
    assert math.isclose(piece["ground_point"][2], 0.9 * math.sin(math.radians(20)))
    assert math.isclose(piece["course_length_m"], run + 0.8 - 0.1)
    slope, ground = local_plane(piece["profile"], 0.3)
    assert math.isclose(slope, -20.0)
    assert local_plane(piece["profile"], run + 0.2)[0] == 0.0
    assert piece["sdf"].count("<link ") == 1      # the level part is the world ground at z = 0


def test_uphill_course_unchanged():
    c = {"type": "course", "name": "U", "layout": [{"flat": 0.5}, {"ramp": 0.7, "deg": 20}]}
    piece = sc.terrain(c, (0.0, 0.0), "scn_u")
    assert piece["ground_point"] == (0.0, 0.0, 0.0) and piece["slope_deg"] == 0.0
    assert math.isclose(piece["course_length_m"], 0.5 + 0.7 * math.cos(math.radians(20)) - 0.1)
