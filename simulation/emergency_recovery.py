"""Deterministic fictional refugee transfer using standalone Colony prototype."""
from dataclasses import dataclass, replace
from typing import Tuple
from .population_organization import Colony, BREEDERS, nonnegative

RISK_FACTORS=("population_loss","defense_failure","leadership_loss","breeder_loss","nursery_threat",
              "food_depletion","escape_constraints","enemy_pressure","disease","imminent_destruction")
HABITAT_FACTORS=("food","water","predator_safety","enemy_safety","shelter","temperature","resources",
                 "low_competition","nursery","expansion","allies","concealment")
CARE=frozenset(("Caregiver","Incubator","Nursery Guardian"))

def percent(v):
    if type(v) is not int or not 0<=v<=100: raise ValueError("expected integer 0..100")
    return v

def assess_risk(factors):
    if set(factors)!=set(RISK_FACTORS): raise ValueError("incomplete risk observations")
    for v in factors.values(): percent(v)
    # Worst critical condition can outweigh otherwise favorable averages.
    score=max(round(sum(factors.values())/len(factors)),round(.8*max(factors.values())))
    if factors["imminent_destruction"]>=80: score=max(score,80)
    return score, "critical" if score>=60 else "monitor" if score>=35 else "stable"

@dataclass(frozen=True)
class Habitat:
    id: str
    factors: Tuple[Tuple[str,int],...]
    accessible: bool
    compatible: bool
    verified: bool
    expires: int
    authorized: bool
    def __post_init__(self):
        if not self.id or len(self.factors)!=len(HABITAT_FACTORS) or set(dict(self.factors))!=set(HABITAT_FACTORS):
            raise ValueError("invalid habitat")
        for _,v in self.factors: percent(v)
        nonnegative(self.expires)

def habitat_score(habitat,tick,has_young=False):
    nonnegative(tick)
    if not (habitat.accessible and habitat.compatible and habitat.verified and habitat.authorized and tick<habitat.expires):
        return None
    f=dict(habitat.factors)
    critical=("food","water","temperature","enemy_safety","shelter")+ (("nursery",) if has_young else ())
    if any(f[k]<40 for k in critical): return None
    score=round(sum(f.values())/len(f))
    return score if score>=60 else None

def select_habitat(candidates,tick,has_young=False):
    viable=[(score,h.id) for h in candidates if (score:=habitat_score(h,tick,has_young)) is not None]
    return sorted(viable,key=lambda x:(-x[0],x[1]))[0][1] if viable else None

@dataclass(frozen=True)
class Transfer:
    origin: Colony
    destination: Colony
    moved: Tuple[str,...]=()
    food_spent: int=0
    reason: str="blocked"

def evacuate(origin,destination,*,event_id,leader_id,roster,willing_adults,authorized_dependents,
             habitat,tick,food_to_carry,travel_food):
    """Atomic abstract arrival. Route/permission checks are supplied by caller.
    No alpha permission is required for the eligible reproductive leader.
    Destination must be a distinct colony object with disjoint identities.
    """
    nonnegative(tick); nonnegative(food_to_carry); nonnegative(travel_food)
    def blocked(reason): return Transfer(origin,destination,reason=reason)
    if not event_id or origin is destination: raise ValueError("invalid transaction")
    if event_id in origin.events or event_id in destination.events: return blocked("replay")
    if {m.id for m in origin.members}&{m.id for m in destination.members}: return blocked("duplicate identity")
    if origin.maturity!=destination.maturity: return blocked("incompatible lifecycle policy")
    if origin.tick!=tick or destination.tick!=tick: return blocked("clock mismatch")
    leader=origin.get(leader_id)
    if leader_id!=origin.reproductive_leader or not origin.available(leader): return blocked("no eligible reproductive leader")
    ids=tuple(roster)
    if not ids or len(set(ids))!=len(ids) or leader_id not in ids: return blocked("invalid roster")
    selected=tuple(origin.get(i) for i in ids)
    if any(m is None or not m.alive or m.deployed for m in selected): return blocked("unavailable survivor")
    adults=[m for m in selected if m.age>=origin.maturity]
    young=[m for m in selected if m.age<origin.maturity]
    if any(m.id not in willing_adults for m in adults): return blocked("unwilling adult")
    if any(m.id not in authorized_dependents for m in young): return blocked("unauthorized dependent")
    if young and not any(m.role in CARE and m.role in m.qualified for m in adults): return blocked("missing care")
    if habitat_score(habitat,tick,bool(young)) is None: return blocked("unsuitable refuge")
    residents=sum(m.alive for m in destination.members)
    nursery=sum(m.alive and m.age<destination.maturity for m in destination.members)
    if residents+len(ids)>destination.capacity or nursery+len(young)>destination.nursery_slots: return blocked("refuge capacity")
    if origin.food<food_to_carry+travel_food: return blocked("insufficient food")
    source=replace(origin,members=tuple(m for m in origin.members if m.id not in ids),food=origin.food-food_to_carry-travel_food,
                   leader="" if origin.leader in ids else origin.leader,reproductive_leader="",events=origin.events|{event_id})
    target=replace(destination,members=destination.members+selected,food=destination.food+food_to_carry,
                   reproductive_leader=destination.reproductive_leader or leader_id,events=destination.events|{event_id})
    return Transfer(source,target,ids,travel_food,"arrived")

def reproductive_candidates(colony,lineage):
    """Preliminary eligible breeder count; not proof of diversity/fertility."""
    return tuple(m.id for m in colony.members if m.lineage==lineage and colony.available(m)
                 and m.role in BREEDERS and m.role in m.qualified)
