import numpy as np
import pytest

from hexapod_evaluation.ai_sim2real_check import latched_support, rpy_quat, spearman
from hexapod_evaluation.metrics import quat_to_rpy


def test_spearman_with_ties():
    assert spearman([1, 2, 3, 4], [10, 20, 30, 40]) == pytest.approx(1.0)
    assert spearman([1, 2, 3, 4], [4, 3, 2, 1]) == pytest.approx(-1.0)
    assert spearman([1, 2, 2, 3], [1, 2, 3, 4]) == pytest.approx(0.9486833)


def test_rpy_quat_matches_the_metrics_convention():
    roll, pitch, yaw = quat_to_rpy(rpy_quat(0.2, -0.5))
    assert (roll, pitch, yaw) == pytest.approx((0.2, -0.5, 0.0))


def test_latched_support():
    contact = np.array([[0], [1], [0], [1], [0], [0]], bool)   # lands, flickers, lifts off
    swing = np.array([[0], [0], [0], [0], [1], [1]], bool)
    # planned stance but not landed yet: no; unloaded for an instant: yes; in swing: no
    assert latched_support(contact, swing)[:, 0].tolist() == [False, True, True, True, False, False]
