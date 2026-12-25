from hexapod_gait_selector.gait_selector_node import keep_unless_better


def _choice(tripod, ripple):
    return {"gait": "ripple", "confidence": 0.6, "per_gait": {"tripod": {"score": tripod}, "ripple": {"score": ripple}}}


def test_small_gain_keeps_the_gait_and_a_large_one_switches():
    assert keep_unless_better(_choice(0.00, 0.05), "tripod", 0.1)["gait"] == "tripod"
    out = keep_unless_better(_choice(-0.80, 0.05), "tripod", 0.1)
    assert out["gait"] == "ripple" and out["confidence"] == 1.0


def test_off_or_no_current_gait_changes_nothing():
    choice = _choice(0.0, 0.05)
    assert keep_unless_better(choice, "tripod", 0.0) is choice
    assert keep_unless_better(choice, None, 0.1) is choice


def test_tripod_first_rule_switches_only_before_a_steep_climb():
    from hexapod_gait_selector.rule_based import select_tripod_first
    nan = float("nan")
    assert [select_tripod_first(s, 0.02) for s in (0.0, -0.4, 0.1, 0.3, nan)] == ["tripod"] * 3 + ["ripple"] * 2
