import copy
from pathlib import Path

import pytest
import yaml

from hexapod_locomotion import hw_params

SRC = Path(__file__).resolve().parents[2]
CONFIG = yaml.safe_load((SRC / "hexapod_bringup/config/hw_sets.yaml").read_text())
URDF = ('<robot name="r"><link name="a"><visual><geometry><box size="{v}"/></geometry></visual>'
        '<inertial><mass value="{m}"/></inertial></link></robot>')


def test_hw_v1_is_the_robot_of_the_earlier_runs():
    p = hw_params.resolve(CONFIG, "hw_v1")
    gain = yaml.safe_load((SRC / "hexapod_bringup/config/controllers_sim_real.yaml").read_text())
    assert hw_params.position_gain(p) == gain["gz_ros_control"]["ros__parameters"]["position_proportional_gain"]
    assert gain["controller_manager"]["ros__parameters"]["update_rate"] == hw_params.CONTROL_RATE_HZ
    assert (p["servo_effort_nm"], p["servo_velocity_rad_s"], p["slew_rad_s"]) == (3.29, 3.65, 3.3)


def test_every_set_resolves():
    for name in CONFIG["sets"]:
        assert hw_params.resolve(CONFIG, name).keys() == CONFIG["sets"]["hw_v1"].keys()


def test_bad_input_is_refused():
    for name, overrides in (("nope", {}), ("hw_v1", {"tau": 0.1}), ("hw_v1", {"servo_tau_s": 0.01}),
                            ("hw_v1", {"slew_rad_s": 0}), ("hw_v1", {"femur_deg": [10, -10]})):
        with pytest.raises(ValueError):
            hw_params.resolve(CONFIG, name, overrides)


def test_hash_follows_the_physics_only():
    before = copy.deepcopy(CONFIG)
    p = hw_params.resolve(CONFIG, "hw_v1")
    base = hw_params.run_hash(p, URDF.format(v=1, m=1), {"c": 1})
    assert base == hw_params.run_hash(p, URDF.format(v=2, m=1), {"c": 1})      # visual only
    assert base != hw_params.run_hash(p, URDF.format(v=1, m=2), {"c": 1})      # mass
    assert base != hw_params.run_hash(p, URDF.format(v=1, m=1), {"c": 2})      # gait
    slower = hw_params.resolve(CONFIG, "hw_v1", {"servo_tau_s": 0.1})
    assert base != hw_params.run_hash(slower, URDF.format(v=1, m=1), {"c": 1})
    assert CONFIG == before                                                    # overrides do not leak
