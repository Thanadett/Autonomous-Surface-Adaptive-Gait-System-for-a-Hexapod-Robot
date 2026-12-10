from hexapod_locomotion.teleop_joy import JoyLayout, JoyMapper

LB, RB, A, UP, RIGHT = 9, 10, 0, 11, 14


def buttons(*pressed, n=15):
    return [1 if i in pressed else 0 for i in range(n)]


def axes(lx=0.0, ly=0.0, rx=0.0):
    return [lx, ly, rx, 0.0, 0.0, 0.0]


def test_nothing_moves_without_deadman():
    mapper = JoyMapper(JoyLayout())
    actions = mapper.update(axes(ly=1.0, rx=1.0), buttons(RB, A, UP))
    assert actions.twist == (0.0, 0.0, 0.0)
    assert not actions.next_gait and actions.gesture is None and actions.height_delta == 0


def test_sticks_with_deadman_and_deadzone():
    mapper = JoyMapper(JoyLayout(deadzone=0.1))
    actions = mapper.update(axes(lx=0.05, ly=1.0, rx=-1.0), buttons(LB))
    assert actions.twist == (1.0, 0.0, -1.0)
    actions = mapper.update(axes(ly=0.55), buttons(LB))
    assert abs(actions.twist[0] - 0.5) < 1e-9


def test_buttons_fire_once_per_press():
    mapper = JoyMapper(JoyLayout())
    first = mapper.update(axes(), buttons(LB, RB, A, UP, RIGHT))
    assert first.next_gait and first.gesture == "bow" and first.height_delta == 1
    assert abs(first.speed_delta - 0.1) < 1e-9
    held = mapper.update(axes(), buttons(LB, RB, A, UP, RIGHT))
    assert not held.next_gait and held.gesture is None and held.height_delta == 0 and held.speed_delta == 0
    mapper.update(axes(), buttons(LB))
    again = mapper.update(axes(), buttons(LB, RB))
    assert again.next_gait


def test_short_buttons_array_is_safe():
    mapper = JoyMapper(JoyLayout())
    actions = mapper.update([], [])
    assert actions.twist == (0.0, 0.0, 0.0)
