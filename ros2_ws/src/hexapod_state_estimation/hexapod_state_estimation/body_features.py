"""Body-state half of TerrainFeatures from on-board signals only (AI pipeline, 18 Dec 2026).

Everything here exists on the real robot as well: the IMU attitude estimate and gyro,
the six foot switches (FootContacts) and the gait plan (LocomotionState.leg_in_swing).
No simulator ground truth, so the same code runs in Gazebo and on the RPi 5.

  tilt_variance  var(roll) + var(pitch) over the window (rad^2)
  contact_ratio  mean fraction of feet in contact over the window
  slip_index     fraction of planned-stance foot samples WITHOUT contact over the window
                 (a foot the gait puts down that does not touch: slipping, sinking,
                 stepping into a hole or onto an edge). 0 = every planned stance foot touched.

contact_ratio / slip_index are NaN until contact messages arrive (the real robot has no
switches fitted yet): NaN, never a made-up value.
"""
from __future__ import annotations

import math
from collections import deque


class BodyFeatureTracker:
    def __init__(self, window_s: float = 1.0, min_span_s: float = 0.5) -> None:
        self.window = float(window_s)
        self.min_span = float(min_span_s)
        self.attitude: deque = deque()     # (t, roll, pitch, roll_rate, pitch_rate)
        self.contacts: deque = deque()     # (t, tuple[bool]*6)
        self.swing: tuple | None = None    # latest planned swing flags
        self.stance_samples: deque = deque()   # (t, planned stance feet, of which without contact)

    def _trim(self, buffer: deque, now: float) -> None:
        while buffer and buffer[0][0] < now - self.window:
            buffer.popleft()

    def add_attitude(self, t: float, roll: float, pitch: float, roll_rate: float, pitch_rate: float) -> None:
        self.attitude.append((t, roll, pitch, roll_rate, pitch_rate))
        self._trim(self.attitude, t)

    def add_swing(self, leg_in_swing) -> None:
        self.swing = tuple(bool(v) for v in leg_in_swing)

    def add_contacts(self, t: float, contact) -> None:
        contact = tuple(bool(v) for v in contact)
        self.contacts.append((t, contact))
        self._trim(self.contacts, t)
        if self.swing is not None:
            stance = [i for i in range(6) if not self.swing[i]]
            missing = sum(1 for i in stance if not contact[i])
            self.stance_samples.append((t, len(stance), missing))
            self._trim(self.stance_samples, t)

    def features(self, now: float) -> dict:
        for buffer in (self.attitude, self.contacts, self.stance_samples):
            self._trim(buffer, now)
        out = {"body_roll_rad": math.nan, "body_pitch_rad": math.nan, "body_roll_rate_rad_s": math.nan,
               "body_pitch_rate_rad_s": math.nan, "tilt_variance": math.nan,
               "contact_ratio": math.nan, "slip_index": math.nan, "valid": False}
        if self.attitude:
            _, roll, pitch, roll_rate, pitch_rate = self.attitude[-1]
            out.update(body_roll_rad=roll, body_pitch_rad=pitch,
                       body_roll_rate_rad_s=roll_rate, body_pitch_rate_rad_s=pitch_rate)
            span = self.attitude[-1][0] - self.attitude[0][0]
            if span >= self.min_span and len(self.attitude) >= 3:
                out["tilt_variance"] = _var([a[1] for a in self.attitude]) + _var([a[2] for a in self.attitude])
                out["valid"] = True
        if self.contacts:
            out["contact_ratio"] = sum(sum(c) for _, c in self.contacts) / (6.0 * len(self.contacts))
        planned = sum(s[1] for s in self.stance_samples)
        if planned > 0:
            out["slip_index"] = sum(s[2] for s in self.stance_samples) / planned
        elif self.contacts:
            out["slip_index"] = 0.0 if self.swing is not None else math.nan
        return out


def _var(values) -> float:
    n = len(values)
    mean = sum(values) / n
    return sum((v - mean) ** 2 for v in values) / n
