import math

from hexapod_state_estimation.body_features import BodyFeatureTracker


def test_tilt_variance_and_validity():
    tr = BodyFeatureTracker(window_s=1.0, min_span_s=0.5)
    assert not tr.features(0.0)["valid"]
    for k in range(60):
        t = k * 0.02
        tr.add_attitude(t, 0.1 if k % 2 else -0.1, 0.0, 0.0, 0.0)
    f = tr.features(60 * 0.02)
    assert f["valid"]
    assert abs(f["tilt_variance"] - 0.01) < 1e-3


def test_contacts_and_slip():
    tr = BodyFeatureTracker()
    assert math.isnan(tr.features(0.0)["contact_ratio"])
    tr.add_swing([True, False, True, False, True, False])        # tripod: 3 in stance
    for k in range(10):
        # one stance foot (index 1) never touches
        tr.add_contacts(k * 0.02, [False, False, False, True, False, True])
    f = tr.features(0.2)
    assert abs(f["contact_ratio"] - 2 / 6) < 1e-9
    assert abs(f["slip_index"] - 1 / 3) < 1e-9
