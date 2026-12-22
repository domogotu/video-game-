"""Original sparse social-history model for fictional actors; no live AI adapter."""
from dataclasses import dataclass, replace
from typing import Tuple, FrozenSet

EVENTS={
    "aid":(12,8,4,-4,-8), "cooperate":(8,6,3,-2,-3),
    "promise_kept":(10,4,3,0,-3), "promise_broken":(-18,-8,-5,2,15),
    "conflict":(-8,-10,2,10,16), "escape":(0,0,3,8,4),
    "reconcile":(10,6,2,-5,-20), "betrayal":(-30,-20,-8,8,28),
    "achievement":(0,0,12,0,0),
}
def bounded(n):
    return max(0,min(100,n))

@dataclass(frozen=True)
class Actor:
    id: str
    kind: str="individual"
    alive: bool=True
    def __post_init__(self):
        if not self.id or self.kind not in ("individual","faction"): raise ValueError("invalid actor")

@dataclass(frozen=True)
class Event:
    id: str
    observer: str
    subject: str
    kind: str
    tick: int
    source: str="direct"
    confidence: int=100
    origin: str=""
    def __post_init__(self):
        if not self.id or not self.observer or not self.subject or self.subject==self.observer or self.kind not in EVENTS:
            raise ValueError("invalid event")
        if type(self.tick) is not int or self.tick<0 or type(self.confidence) is not int or not 0<=self.confidence<=100:
            raise ValueError("invalid time or confidence")
        if self.source not in ("direct","reported","historical"): raise ValueError("invalid source")
        if self.source!="direct" and not self.origin: raise ValueError("missing provenance")

@dataclass(frozen=True)
class Edge:
    observer: str
    subject: str
    trust: int=50
    affinity: int=50
    respect: int=0
    fear: int=0
    grievance: int=0
    last_direct_tick: int=-1

@dataclass(frozen=True)
class History:
    actors: Tuple[Actor,...]
    events: Tuple[Event,...]=()
    edges: Tuple[Edge,...]=()
    def __post_init__(self):
        if len({a.id for a in self.actors})!=len(self.actors): raise ValueError("duplicate actor")
    def get(self,id): return next((a for a in self.actors if a.id==id),None)
    def edge(self,observer,subject):
        return next((e for e in self.edges if (e.observer,e.subject)==(observer,subject)),Edge(observer,subject))

def observe(history,event,*,delivered=False):
    """Direct evidence must be authenticated by future world adapter.
    Reports/lore are retained as attributed knowledge, not personal encounters.
    """
    a,b=history.get(event.observer),history.get(event.subject)
    if a is None or b is None or not a.alive: return history
    if event.source!="direct" and not delivered: return history
    if any(e.observer==event.observer and e.id==event.id for e in history.events): return history
    if event.source!="direct":
        # A second relay of the same underlying origin is not independent evidence.
        if any(e.observer==event.observer and e.origin==event.origin and e.subject==event.subject and e.kind==event.kind for e in history.events):
            return history
        return replace(history,events=history.events+(event,))
    if not b.alive: return history
    edge=history.edge(event.observer,event.subject)
    if event.tick<edge.last_direct_tick: return history
    ds=tuple(round(v*event.confidence/100) for v in EVENTS[event.kind])
    values=tuple(bounded(getattr(edge,k)+v) for k,v in zip(("trust","affinity","respect","fear","grievance"),ds))
    updated=Edge(event.observer,event.subject,*values,last_direct_tick=event.tick)
    return replace(history,events=history.events+(event,),edges=tuple(e for e in history.edges if (e.observer,e.subject)!=(event.observer,event.subject))+(updated,))

def relationship(edge):
    if edge.grievance>=60 and edge.trust<=40: return "rivalry"
    if edge.trust>=70 and edge.affinity>=65: return "friendship"
    if edge.fear>=65: return "fearful"
    if edge.trust<=25: return "estranged"
    return "neutral"

def calm(history,observer,subject,tick):
    """Time decay; repeat calls for same tick cannot repeatedly reduce grievance.
    Reconciliation itself is recorded separately as an observed interaction.
    """
    e=history.edge(observer,subject)
    a=history.get(observer)
    if not a or not a.alive or type(tick) is not int or tick<=e.last_direct_tick or e.last_direct_tick<0: return history
    delta=(tick-e.last_direct_tick)//5
    if not delta: return history
    n=replace(e,grievance=bounded(e.grievance-delta),fear=bounded(e.fear-delta),last_direct_tick=e.last_direct_tick+delta*5)
    return replace(history,edges=tuple(n if x==e else x for x in history.edges))

def terminal_defeat(history,id):
    """Keep historical actor ID, never create replacement with same identity."""
    a=history.get(id)
    if a is None or not a.alive: return history
    return replace(history,actors=tuple(replace(x,alive=False) if x.id==id else x for x in history.actors))

def recognition(history,observer,subject):
    return any(e.observer==observer and e.subject==subject and e.source=="direct" and e.confidence>=70 for e in history.events)

def promotion_eligible(history,actor,authority,*,vacancy,qualified,permission):
    """No promotion from reputation alone; returns eligibility only."""
    a=history.get(actor); b=history.get(authority)
    return bool(a and b and a.alive and b.alive and vacancy and qualified and permission and
                any(e.observer==authority and e.subject==actor and e.kind=="achievement" and e.source=="direct" and e.confidence>=70 for e in history.events))
