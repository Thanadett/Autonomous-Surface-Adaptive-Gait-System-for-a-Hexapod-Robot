"""Foothold adaptation from foot contacts (P5 of the simulation plan, 19 Dec 2026). Off by default.

Without it the planner is blind: every foot is put down at body height, whatever is there. A foot
that meets a block early pushes the body up, one that steps into a hole hangs in the air.
With it, each leg carries an offset (x, y, z) from its planned path:

  early contact  in the second half of the swing: the foot stops where it touched. It then moves
                 back with the stance velocity like the feet on the ground, and keeps its height
                 and place through the next stance.
  late contact   at the start of the stance: the foot goes on down, at most MAX_DOWN, until it
                 touches.
  next swing     the offset fades out in the first 60 % of the swing.
  body height    the mean height offset of the feet on the ground is drained slowly (DRAIN_S), so
                 the body follows the terrain up and down.

The contact seen at time t belongs to the command of ~latency_s earlier (transport, servo lag), so
the height kept is the one commanded then. In simulation the input is the contact sensor
(/foot_contacts, contacts_aggregator.py), later the limit switches; debounce = the number of equal
readings in a row that count.
Pure Python + numpy, no ROS.
"""
from __future__ import annotations

from collections import deque

import numpy as np

from .trajectory import smoothstep5

EARLY_FROM = 0.5       # share of the swing after which a touch counts as the landing
LATE_UNTIL = 0.6       # share of the stance during which a foot still reaches down (0.35 until 22 Dec 2026)
MAX_UP = 0.045
MAX_DOWN = 0.020
DOWN_RATE = 0.05       # m/s (0.08 until 22 Dec 2026: with ~0.1 s from command to reported contact the foot
                       # was 8-16 mm too deep when the contact came)
# A touch within DEADBAND of the planned ground is the planned ground (22 Dec 2026). Without it, on flat
# ground with 4-5 feet down (Ripple/Wave) a new foot often carries no load and reports no contact; the
# adapter reached down and kept the foot 3-16 mm too deep, or landed it 4-5 mm too high, the body
# rocked onto those feet, the others hovered and the errors built up until the front legs ran out of
# reach (P5: Ripple/Wave 7-14 % slower, ~2,500 IK failures per run, 0 without the adapter).
DEADBAND = 0.008
UP_RATE = 0.25         # m/s, from the commanded height back to the touched one
DRAIN_S = 0.8
FADE_UNTIL = 0.6       # share of the swing in which an old offset fades out


class FootholdAdapter:
    def __init__(self, legs, latency_s: float = 0.08, debounce: int = 2) -> None:
        self.legs = tuple(legs)
        self.latency_s = float(latency_s)
        self.debounce = max(1, int(debounce))
        self.reset()

    def reset(self) -> None:
        self.offset = {leg: np.zeros(3) for leg in self.legs}       # in use now
        self.at_liftoff = {leg: np.zeros(3) for leg in self.legs}
        self.landed = {leg: True for leg in self.legs}
        self.goal_z = {leg: None for leg in self.legs}
        self.was_swing = {leg: False for leg in self.legs}
        self.airborne = {leg: False for leg in self.legs}
        self.contact = {leg: False for leg in self.legs}
        self._count = {leg: 0 for leg in self.legs}
        self._heights = {leg: deque(maxlen=32) for leg in self.legs}
        self.time = 0.0
        self.fresh = False
        self._last = {}                                             # last foot point commanded
        self.early = self.late = self.ignored = 0                   # events, for logs and tests
        self.events = deque(maxlen=256)                             # (time, leg, kind, share, touched z, planned z)

    def set_contacts(self, contacts, fresh: bool = True) -> None:
        """One reading per control tick. fresh=False (sensor lost): offsets fade to the blind gait."""
        self.fresh = bool(fresh)
        for leg, value in zip(self.legs, contacts):
            if bool(value) == self.contact[leg]:
                self._count[leg] = 0
                continue
            self._count[leg] += 1
            if self._count[leg] >= self.debounce:
                self.contact[leg], self._count[leg] = bool(value), 0

    def _height_before(self, leg: str) -> float | None:
        wanted = self.time - self.latency_s
        for stamp, z in reversed(self._heights[leg]):
            if stamp <= wanted + 1e-9:
                return z
        return self._heights[leg][0][1] if self._heights[leg] else None

    def apply(self, leg: str, phase: float, duty: float, planned: np.ndarray, stance_velocity_xy,
              dt: float, max_up: float, stance_s: float = 0.6) -> np.ndarray:
        """Offset of this leg from its nominal foot point. planned = the gait's own offset (stride
        x, y and lift z) at `phase`, which is the look-ahead phase of the command."""
        off = self.offset[leg]
        swing = phase >= duty
        if swing:
            s = (phase - duty) / (1.0 - duty)
            if not self.was_swing[leg]:
                self.at_liftoff[leg] = off.copy()
                self.landed[leg], self.airborne[leg], self.goal_z[leg] = False, False, None
            if not self.landed[leg]:
                off = self.at_liftoff[leg] * (1.0 - smoothstep5(min(1.0, s / FADE_UNTIL)))
                if self.fresh and not self.contact[leg]:
                    self.airborne[leg] = True
                if self.fresh and self.airborne[leg] and s > EARLY_FROM and self.contact[leg]:
                    touched = self._height_before(leg)
                    # never below the path: an early landing is at or above the planned ground
                    goal = float(np.clip((planned + off)[2] if touched is None else touched, 0.0, MAX_UP))
                    if goal >= DEADBAND:
                        self.landed[leg], self.goal_z[leg] = True, goal
                        self.early += 1
                        self.events.append((self.time, leg, "early", s, goal, float((planned + off)[2])))
                    else:
                        self.ignored += 1                            # the planned ground: finish the swing
                        self.airborne[leg] = False                   # count it once
            if self.landed[leg]:
                # keep the foot still on the ground: last foot point, moved with the stance velocity
                last = self._last.get(leg, planned + off)
                foot = last + np.array((-stance_velocity_xy[0] * dt, -stance_velocity_xy[1] * dt, 0.0))
                foot[2] = min(self.goal_z[leg], last[2] + UP_RATE * dt) if self.goal_z[leg] > last[2] else \
                    max(self.goal_z[leg], last[2] - UP_RATE * dt)
                off = foot - planned
        else:
            if self.was_swing[leg] and not self.landed[leg]:
                off = np.zeros(3)                                    # planned landing
            p = phase / duty
            if self.landed[leg] and self.goal_z[leg] is not None and abs(off[2] - self.goal_z[leg]) > 1e-6:
                step = UP_RATE * dt
                off = off + np.array((0.0, 0.0, float(np.clip(self.goal_z[leg] - off[2], -step, step))))
            elif not self.landed[leg]:
                if self.contact[leg] or not self.fresh:
                    self.landed[leg] = True
                    if self.contact[leg] and off[2] < -1e-4:
                        self.late += 1
                        touched = self._height_before(leg)           # not deeper than where it touched
                        goal = float(np.clip(off[2] if touched is None else touched, -MAX_DOWN, 0.0))
                        self.goal_z[leg] = goal if goal <= -DEADBAND else 0.0
                        self.events.append((self.time, leg, "late", p, self.goal_z[leg], float(off[2])))
                elif p * stance_s < self.latency_s + (self.debounce + 1) * dt:
                    pass                                             # a normal landing is not reported yet
                elif p < LATE_UNTIL and off[2] > -MAX_DOWN:
                    off = off + np.array((0.0, 0.0, -min(DOWN_RATE * dt, MAX_DOWN + off[2])))
                else:
                    self.landed[leg] = True                          # nothing there within reach
        if not self.fresh:
            off = off * max(0.0, 1.0 - dt / 0.5)
        foot = planned + off
        if foot[2] > max_up:
            off = off - np.array((0.0, 0.0, foot[2] - max_up))
            foot = planned + off
        self.offset[leg], self.was_swing[leg] = off, swing
        self._last[leg] = foot.copy()
        self._heights[leg].append((self.time, float(foot[2])))
        return foot

    def drop(self, leg: str) -> None:
        """Forget this leg's adaptation (its target was out of reach): blind gait for it until it lands again."""
        self.offset[leg] = np.zeros(3)
        self.at_liftoff[leg] = np.zeros(3)
        self.goal_z[leg] = 0.0 if self.landed[leg] else None
        self._last.pop(leg, None)
        self.events.append((self.time, leg, "drop", 0.0, 0.0, 0.0))

    def end_tick(self, dt: float, stance_legs) -> None:
        """Let the body follow the ground: drain the mean height offset of the feet on the ground."""
        self.time += dt
        stance = [leg for leg in stance_legs if self.landed[leg]]
        if len(stance) < 3:
            return
        shift = float(np.mean([self.offset[leg][2] for leg in stance])) * min(1.0, dt / DRAIN_S)
        for leg in stance:
            self.offset[leg] = self.offset[leg] - np.array((0.0, 0.0, shift))
            if leg in self._last:
                self._last[leg][2] -= shift
            if self.goal_z[leg] is not None:
                self.goal_z[leg] -= shift
