"""Standalone fictional lineage/occupation prototype, not world-authoritative."""
from dataclasses import dataclass, replace
from typing import Tuple, FrozenSet

BREEDERS=frozenset(("Primary Breeder","Secondary Breeder"))
COMBAT=frozenset(("Attacker","Defender","Reserve Unit","Guardian","Escort"))
def nonnegative(n):
    if type(n) is not int or n<0: raise ValueError("invalid count")
    return n

@dataclass(frozen=True)
class Individual:
    id: str
    species: str
    lineage: str
    generation: int=0
    parents: Tuple[str,...]=()
    age: int=0
    germline: FrozenSet[str]=frozenset()
    learned: FrozenSet[str]=frozenset()
    qualified: FrozenSet[str]=frozenset()
    role: str="Juvenile"
    alive: bool=True
    deployed: bool=False

@dataclass(frozen=True)
class Colony:
    members: Tuple[Individual,...]
    food: int
    capacity: int
    nursery_slots: int
    maturity: int=3
    tick: int=0
    events: FrozenSet[str]=frozenset()
    leader: str=""
    reproductive_leader: str=""

    def __post_init__(self):
        for v in (self.food,self.capacity,self.nursery_slots,self.maturity,self.tick): nonnegative(v)
        if self.maturity<1 or len({m.id for m in self.members})!=len(self.members):
            raise ValueError("invalid colony")
        if sum(m.alive for m in self.members)>self.capacity: raise ValueError("capacity exceeded")
        for m in self.members:
            nonnegative(m.age); nonnegative(m.generation)
            if not m.id or not m.species or not m.lineage: raise ValueError("invalid identity")
            if m.deployed and (not m.alive or m.age<self.maturity or m.role not in COMBAT):
                raise ValueError("invalid deployment")

    def get(self, id):
        return next((m for m in self.members if m.id==id),None)

    def update(self, member):
        if self.get(member.id) is None: raise ValueError("unknown individual")
        return replace(self,members=tuple(member if m.id==member.id else m for m in self.members))

    def available(self,m):
        return m is not None and m.alive and not m.deployed and m.age>=self.maturity

def breed(colony, event_id, child_id, parent_ids, *, verified_compatibility, diversity_cleared,
          allowed_germline, food_cost=5):
    """Same species/lineage only, dual-parent abstract mode; no automatic hybrids.
    Compatibility and diversity flags stand in for future authoritative evidence checks.
    """
    nonnegative(food_cost)
    if food_cost<1 or not event_id or not child_id: raise ValueError("invalid birth request")
    if event_id in colony.events or colony.get(child_id) or not verified_compatibility or not diversity_cleared:
        return colony
    if len(parent_ids)!=2 or len(set(parent_ids))!=2: return colony
    a,b=(colony.get(i) for i in parent_ids)
    if not all(colony.available(m) and m.role in BREEDERS and m.role in m.qualified for m in (a,b)):
        return colony
    if a.species!=b.species or a.lineage!=b.lineage or a.id in b.parents or b.id in a.parents or set(a.parents)&set(b.parents):
        return colony
    resident=sum(m.alive for m in colony.members)
    juveniles=sum(m.alive and m.age<colony.maturity for m in colony.members)
    caregiver=any(colony.available(m) and m.role in ("Caregiver","Incubator","Nursery Guardian") and m.role in m.qualified for m in colony.members)
    if resident>=colony.capacity or juveniles>=colony.nursery_slots or not caregiver or colony.food<food_cost: return colony
    # Conservative inheritance: both parents' stable, approved traits only.
    child=Individual(child_id,a.species,a.lineage,max(a.generation,b.generation)+1,tuple(parent_ids),
                     germline=a.germline & b.germline & frozenset(allowed_germline))
    return replace(colony,members=colony.members+(child,),food=colony.food-food_cost,events=colony.events|{event_id})

def advance(colony, ticks=1):
    """Care and food permit juvenile development; no automatic births."""
    nonnegative(ticks)
    if ticks>1000: raise ValueError("tick budget")
    for _ in range(ticks):
        juveniles=[m for m in colony.members if m.alive and m.age<colony.maturity]
        care=any(colony.available(m) and m.role in ("Caregiver","Incubator","Nursery Guardian") and m.role in m.qualified for m in colony.members)
        can_grow=care and colony.food>=len(juveniles)
        members=[]
        for m in colony.members:
            if not m.alive or (m.age<colony.maturity and not can_grow): members.append(m); continue
            age=m.age+1
            members.append(replace(m,age=age,role="Unassigned" if m.role=="Juvenile" and age>=colony.maturity else m.role))
        colony=replace(colony,members=tuple(members),tick=colony.tick+1,food=colony.food-(len(juveniles) if can_grow else 0))
    return colony

def reassign(colony,id,role):
    m=colony.get(id)
    if not colony.available(m) or role not in m.qualified or id in (colony.leader,colony.reproductive_leader): return colony
    return colony.update(replace(m,role=role))

def terminal_defeat(colony,id):
    m=colony.get(id)
    if m is None or not m.alive: return colony
    c=colony.update(replace(m,alive=False,deployed=False))
    return replace(c,leader="" if c.leader==id else c.leader,reproductive_leader="" if c.reproductive_leader==id else c.reproductive_leader)

def succeed(colony,office,candidate):
    if office not in ("leader","reproductive_leader"): raise ValueError("invalid office")
    current=colony.get(getattr(colony,office))
    if current and current.alive: return colony
    m=colony.get(candidate)
    needed="Alpha" if office=="leader" else "Bloodline Overseer"
    if not colony.available(m) or needed not in m.qualified: return colony
    return replace(colony,**{office:candidate})

def mobilize(colony,requested):
    """Mark existing trained individuals deployed; no spawning."""
    nonnegative(requested)
    eligible=sorted((m for m in colony.members if colony.available(m) and m.role in COMBAT and m.role in m.qualified and m.id not in (colony.leader,colony.reproductive_leader)),key=lambda m:m.id)
    ids=tuple(m.id for m in eligible[:requested])
    return replace(colony,members=tuple(replace(m,deployed=True) if m.id in ids else m for m in colony.members)),ids
