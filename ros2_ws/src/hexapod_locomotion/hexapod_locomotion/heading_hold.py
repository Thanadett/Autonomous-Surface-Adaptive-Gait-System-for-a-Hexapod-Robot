"""Heading hold (25 Dec 2026): keep walking in the direction the walk started in.

P4b / P4c: the runs commanded linear.x only, a foot catching a block edge turned the robot by up to
56 deg and nothing turned it back, so it walked off the side of the course. This turns the heading
error into angular.z:
    wz = clip(kp * (error beyond the deadband), +-limit),  limit = min(max_rate, share * v / FOOT_RADIUS)
The limit scales with the walking speed because turning uses up stride: at 0.2 rad/s the feet move
~60 mm/s, more than Wave walks at. The heading is captured when a straight walk starts and dropped
when the operator turns, stops, or the heading goes stale. It corrects the direction only: a sideways
offset that already happened stays.
"""
from __future__ import annotations

import math

FOOT_RADIUS_M = 0.30


class HeadingHold:
    def __init__(self, kp: float = 1.0, max_rate: float = 0.20, deadband: float = math.radians(2.0),
                 share: float = 0.5) -> None:
        self.kp, self.max_rate, self.deadband, self.share = kp, max_rate, deadband, share
        self.target: float | None = None

    def correction(self, heading: float | None, vx: float, vy: float, wz: float) -> float:
        """angular.z to command (rad/s); `heading` in rad, None = unknown / stale."""
        speed = math.hypot(vx, vy)
        if heading is None or not math.isfinite(heading) or speed < 1e-3 or abs(wz) > 1e-3:
            self.target = None
            return wz
        if self.target is None:
            self.target = heading
        error = math.remainder(self.target - heading, 2.0 * math.pi)
        beyond = math.copysign(max(0.0, abs(error) - self.deadband), error)
        limit = min(self.max_rate, self.share * speed / FOOT_RADIUS_M)
        return max(-limit, min(limit, self.kp * beyond))
