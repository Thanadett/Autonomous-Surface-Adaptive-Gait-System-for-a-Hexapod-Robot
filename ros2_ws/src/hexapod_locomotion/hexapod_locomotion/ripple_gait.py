from .gait_base import GaitBase

LEG_SEQUENCE = (
    "rear_right",
    "middle_left",
    "front_right",
    "rear_left",
    "middle_right",
    "front_left",
)


class RippleGait(GaitBase):
    """Alternating sides, one-sixth of a cycle apart -- medium stability."""

    duty_factor = 2 / 3
    offsets = {name: index / 6 for index, name in enumerate(LEG_SEQUENCE)}


# In-between gaits that can take Ripple's place (24 Dec 2026, experimental, simulation only): the best leg
# sequences of an exhaustive search on a 1/12-cycle grid (scripts/gait_search.py). Chosen with the
# locomotion parameter ripple_variant; everything downstream still calls the gait "ripple".
#   mid_a  duty 7/12, between Tripod and Ripple     mid_b  duty 3/4, between Ripple and Wave
_ORDER = ("front_left", "middle_left", "rear_left", "front_right", "middle_right", "rear_right")
VARIANTS = {
    "": (RippleGait.duty_factor, dict(RippleGait.offsets)),
    "mid_a": (7 / 12, {leg: k / 12 for leg, k in zip(_ORDER, (0, 5, 10, 6, 11, 4))}),
    "mid_b": (3 / 4, {leg: k / 12 for leg, k in zip(_ORDER, (0, 3, 6, 6, 9, 0))}),
}


def use_ripple_variant(name: str) -> None:
    """Process-wide: call before the planner is created."""
    if name not in VARIANTS:
        raise ValueError(f"unknown ripple_variant '{name}' ({' | '.join(v or repr('') for v in VARIANTS)})")
    RippleGait.duty_factor, RippleGait.offsets = VARIANTS[name]
