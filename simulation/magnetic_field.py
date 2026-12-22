"""Standalone fictional game budget quote; no physics or state changes."""
from dataclasses import dataclass
from math import ceil, isfinite

MASS_LIMITS = (4, 8, 12, 18, 24, 32, 40, 50)
SLOT_LIMITS = (1, 2, 2, 3, 3, 4, 4, 5)
RANGE_LIMITS = (3, 4, 6, 8, 10, 12, 14, 16)

@dataclass(frozen=True)
class Target:
    id: str
    mass: float
    response: float
    distance: float
    permitted: bool = True
    path_clear: bool = True
    anchored: bool = False
    living_or_equipped: bool = False
    match_prop: bool = False

def quote(tier, targets, reserve, seconds=0, baseline=0, pvp=False):
    """Return proposed debit. Raises ValueError on invalid request.
    Permission/path flags are hypothetical caller inputs; production must
    establish them server-side, not trust player-supplied data.
    """
    if type(tier) is not int or not 1 <= tier <= 8:
        raise ValueError("invalid tier")
    def numeric(v):
        return type(v) in (int, float) and isfinite(v) and v >= 0
    if not all(numeric(v) for v in (reserve, seconds, baseline)):
        raise ValueError("invalid resource or duration")
    if seconds > 12:
        raise ValueError("duration exceeds local field cap")
    targets = tuple(targets)
    slots = min(SLOT_LIMITS[tier-1], 2) if pvp else SLOT_LIMITS[tier-1]
    if not 1 <= len(targets) <= slots:
        raise ValueError("object limit")
    seen = set()
    for t in targets:
        if not isinstance(t, Target) or not isinstance(t.id, str) or not t.id or t.id in seen:
            raise ValueError("invalid or duplicate target")
        seen.add(t.id)
        if not all(numeric(v) for v in (t.mass, t.response, t.distance)) or t.mass == 0 or not 30 <= t.response <= 100:
            raise ValueError("invalid or nonresponsive material")
        if not t.permitted or not t.path_clear or t.anchored or t.living_or_equipped or (pvp and not t.match_prop):
            raise ValueError("protected or inaccessible target")
        if t.distance > RANGE_LIMITS[tier-1]:
            raise ValueError("range limit")
    mass = sum(t.mass for t in targets)
    if mass > MASS_LIMITS[tier-1]:
        raise ValueError("mass limit")
    activation = max(baseline, 3 + sum(ceil(t.mass*100/t.response/4) for t in targets) + ceil(max(t.distance for t in targets)/3))
    debit = activation + 2*seconds
    if debit > reserve:
        raise ValueError("insufficient energy")
    return {"activation": activation, "upkeep": 2*seconds, "debit": debit,
            "remaining": reserve-debit, "mass": mass, "slots": len(targets)}
