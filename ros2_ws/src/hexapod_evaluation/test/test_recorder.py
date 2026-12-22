"""Message pairing of the trial recorder."""
import math

import pytest

pytest.importorskip("rclpy")
from hexapod_evaluation.e2_runner import CONTACT_HOLD_S, latest_at  # noqa: E402


def test_latest_at_ignores_messages_from_the_future():
    history = [(1.00, "a"), (1.02, "b"), (1.40, "c")]     # c was handled before the pose of 1.30
    assert latest_at(history, 1.30) == (1.02, "b")
    assert latest_at(history, 1.40) == (1.40, "c")
    # the foot left the ground at 1.02: at 1.30 it is not in contact (it was, before 19 Dec 2026)
    assert not 1.30 - latest_at(history, 1.30)[0] <= CONTACT_HOLD_S


def test_latest_at_without_any_message():
    stamp, value = latest_at([], 1.0)
    assert stamp == -math.inf and math.isnan(value)
