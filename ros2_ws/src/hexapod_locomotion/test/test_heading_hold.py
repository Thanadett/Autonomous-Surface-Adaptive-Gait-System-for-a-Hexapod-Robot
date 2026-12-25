import math

from hexapod_locomotion.heading_hold import HeadingHold


def test_turns_back_and_holds_inside_the_deadband():
    hold = HeadingHold()
    assert hold.correction(0.3, 0.1, 0.0, 0.0) == 0.0            # captured here
    assert hold.correction(0.3 + math.radians(1.5), 0.1, 0.0, 0.0) == 0.0
    assert hold.correction(0.8, 0.1, 0.0, 0.0) < 0.0             # turned left -> turn right
    assert hold.correction(-0.2, 0.1, 0.0, 0.0) > 0.0


def test_closed_loop_removes_a_40_deg_kick():
    hold, yaw = HeadingHold(), 0.0
    hold.correction(yaw, 0.144, 0.0, 0.0)
    yaw = math.radians(40)
    for _ in range(int(10 / 0.02)):
        yaw += hold.correction(yaw, 0.144, 0.0, 0.0) * 0.02
    assert abs(math.degrees(yaw)) < 2.5


def test_limit_follows_the_walking_speed():
    hold = HeadingHold()
    for speed, limit in ((0.144, 0.20), (0.034, 0.5 * 0.034 / 0.30)):
        hold.target = None
        hold.correction(0.0, speed, 0.0, 0.0)
        assert math.isclose(hold.correction(1.0, speed, 0.0, 0.0), -limit)


def test_operator_turn_stop_and_stale_heading_release_the_target():
    hold = HeadingHold()
    for args, out in (((0.5, 0.1, 0.0, 0.3), 0.3), ((0.5, 0.0, 0.0, 0.0), 0.0), ((None, 0.1, 0.0, 0.0), 0.0)):
        hold.correction(0.0, 0.1, 0.0, 0.0)
        assert hold.correction(*args) == out and hold.target is None
    assert hold.correction(0.5, 0.1, 0.0, 0.0) == 0.0            # the new direction is held


def test_wraps_at_pi():
    hold = HeadingHold()
    hold.correction(math.pi - 0.05, 0.1, 0.0, 0.0)
    assert hold.correction(-math.pi + 0.05, 0.1, 0.0, 0.0) < 0.0
