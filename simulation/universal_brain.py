"""Standalone universal fictional NPC decision kernel; no live world adapter."""
from dataclasses import dataclass, replace
from pathlib import Path
import json
from typing import Tuple

DATA=json.loads((Path(__file__).resolve().parents[1]/"data/behavior/universal_brain.json").read_text())
CATEGORIES=tuple(x["id"] for x in DATA["categories"])
TRAITS=tuple(x["id"] for x in DATA["traits"])
ROLE_FOCUS={
    "Scout":"scouting","Tracker":"tracking","Hunter":"hunting","Defender":"defense",
    "Attacker":"attack","Primary Breeder":"reproduction","Secondary Breeder":"reproduction",
    "Breeder":"reproduction","Mutator":"mutation","Builder":"construction","Healer":"healing",
    "Gatherer":"gathering","Alpha":"leadership","Researcher":"research","Species Researcher":"research",
    "Messenger":"communication","Analyst":"research","Pathfinder":"scouting","Trainer":"learning"
}
FALLBACK={"leadership":"leadership","intelligence":"scouting","combat":"defense",
          "reproduction":"reproduction","infrastructure":"gathering"}
def bounded(n):
    if type(n) is not int or not 0<=n<=100: raise ValueError("expected integer 0..100")
    return n
def clamp(n): return max(0,min(100,round(n)))

@dataclass(frozen=True)
class Brain:
    id: str
    role: str
    traits: Tuple[Tuple[str,int],...]
    proficiency: Tuple[Tuple[str,int],...]
    memory: Tuple[Tuple[str,str],...]=()
    alive: bool=True

def initialize(id,role,traits=None):
    if not id: raise ValueError("missing identity")
    traits=dict(traits or {})
    if not set(traits)<=set(TRAITS): raise ValueError("unknown trait")
    return Brain(id,role,tuple((k,bounded(traits.get(k,50))) for k in TRAITS),
                 tuple((k,0) for k in CATEGORIES))

@dataclass(frozen=True)
class Context:
    """Read-model from actual perception, supply, anatomy and permission checks.
    Eligibility is supplied by future authoritative action adapters, never by role.
    No candidate may be marked ready based solely on unseen or invented evidence.
    """
    eligible: frozenset
    danger: int=20
    hunger: int=20
    injury: int=0
    ally_injury: int=0
    resources: int=50
    novelty: int=30
    home_threat: int=20
    scarcity: int=20
    peace_offer: int=0
    opportunity: int=20
    order: str=""
    order_trust: int=50
    mature: bool=True

    def __post_init__(self):
        if not self.eligible<=set(CATEGORIES): raise ValueError("unknown candidate")
        if self.order and self.order not in CATEGORIES: raise ValueError("unknown order")
        for k in ("danger","hunger","injury","ally_injury","resources","novelty","home_threat","scarcity","peace_offer","opportunity","order_trust"):
            bounded(getattr(self,k))

@dataclass(frozen=True)
class Candidate:
    category: str
    score: int
    eligible: bool

def evaluate(brain,ctx):
    if not brain.alive: return tuple(Candidate(k,0,False) for k in CATEGORIES)
    t=dict(brain.traits); p=dict(brain.proficiency)
    d=ctx.danger; n=ctx.novelty; h=ctx.hunger; r=ctx.resources; o=ctx.opportunity
    raw={
        "scouting":.45*t["curiosity"]+.35*n+.1*t["awareness"]-.3*d,
        "tracking":.3*t["awareness"]+.25*n+.2*t["patience"]+.1*h-.15*d,
        "hunting":.65*h+.2*t["survival_instinct"]+.1*t["aggression"]-.25*d,
        "defense":.55*ctx.home_threat+.25*t["protective_instinct"]+.15*t["courage"],
        "attack":.35*ctx.home_threat+.3*t["aggression"]+.2*t["courage"]-.3*d-.5*ctx.peace_offer,
        "reproduction":.45*t["reproductive_instinct"]+.25*r-.35*d-.25*ctx.scarcity,
        "mutation":.35*t["evolutionary_potential"]+.25*n+.2*r-.3*d,
        "construction":.3*t["resourcefulness"]+.35*ctx.scarcity+.2*o-.2*d,
        "healing":.7*max(ctx.injury,ctx.ally_injury)+.25*t["empathy"]-.15*d,
        "gathering":.4*h+.35*ctx.scarcity+.2*t["resourcefulness"]-.2*d,
        "leadership":.3*t["leadership"]+.25*t["ambition"]+.2*o+.15*ctx.home_threat,
        "research":.4*t["curiosity"]+.35*n+.15*t["intelligence"]-.25*d,
        "communication":.3*t["communication"]+.25*n+.25*ctx.home_threat,
        "cooperation":.35*t["cooperation"]+.25*t["trust"]+.2*ctx.scarcity,
        "independence":.4*t["independence"]+.3*o+.2*t["ambition"]-.25*t["loyalty"],
        "learning":.4*t["learning_potential"]+.25*n+.15*t["determination"]-.2*d,
        "migration":.35*ctx.scarcity+.25*o+.2*d+.15*t["adaptability"],
        "adaptation":.35*t["adaptability"]+.3*n+.15*d,
        "negotiation":.65*ctx.peace_offer+.2*t["social_intelligence"]+.15*t["self-control"],
        "self-preservation":.65*d+.3*ctx.injury+.15*t["survival_instinct"]+.2*t["fear"]-.15*t["courage"]
    }
    focus=ROLE_FOCUS.get(brain.role,FALLBACK.get(DATA["occupations"].get(brain.role,"")))
    out=[]
    for k in CATEGORIES:
        # Job is a small preference, never a hard availability check.
        score=raw[k]+(8 if k==focus else 0)+.08*p[k]
        if k==ctx.order: score+=.12*ctx.order_trust+.06*t["loyalty"]-.12*d
        ready=k in ctx.eligible and (ctx.mature or k not in ("reproduction","attack"))
        out.append(Candidate(k,clamp(score),ready))
    return tuple(out)

def choose(brain,ctx):
    feasible=[c for c in evaluate(brain,ctx) if c.eligible]
    return max(feasible,key=lambda c:(c.score,-CATEGORIES.index(c.category))).category if feasible else "idle"

def learn(brain,category,event_id,success):
    """Idempotent experience; outcome must be supplied by actual execution adapter."""
    if category not in CATEGORIES or not event_id: raise ValueError("invalid outcome")
    if not brain.alive or any(i==event_id for i,_ in brain.memory): return brain
    p=dict(brain.proficiency)
    p[category]=clamp(p[category]+(2 if success else 1))
    return replace(brain,proficiency=tuple((k,p[k]) for k in CATEGORIES),
                   memory=brain.memory+((event_id,category),))
