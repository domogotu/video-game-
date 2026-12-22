"""Standalone, deterministic game-design prototype; not connected to world.py."""
from dataclasses import dataclass, replace
from typing import Tuple
import json

def integer(value, low=0, high=None):
    if type(value) is not int or value < low or (high is not None and value > high):
        raise ValueError("invalid integer")
    return value

@dataclass(frozen=True)
class Report:
    id: str
    faction: str
    witness: str
    target: str
    category: str
    value: str
    observed: int
    arrives: int
    expires: int
    confidence: int
    direct: bool = True

    def __post_init__(self):
        if not all(isinstance(x,str) and x for x in (self.id,self.faction,self.witness,self.target,self.category,self.value)):
            raise ValueError("empty report field")
        integer(self.observed); integer(self.arrives,self.observed)
        integer(self.expires,self.arrives+1); integer(self.confidence,0,100)

@dataclass(frozen=True)
class Archive:
    faction: str
    reports: Tuple[Report,...] = ()

    def receive(self, report, tick):
        integer(tick)
        if report.faction != self.faction or not report.arrives <= tick < report.expires:
            return self
        if any(r.id == report.id for r in self.reports):
            return self
        return replace(self,reports=self.reports+(report,))

    def assess(self, target, category, tick):
        valid=[r for r in self.reports if r.target==target and r.category==category and r.observed<=tick and r.arrives<=tick<r.expires]
        if not valid:
            return ("outdated" if any(r.target==target and r.category==category and r.expires<=tick for r in self.reports) else "unknown",None)
        direct=[r for r in valid if r.direct and r.confidence>=70]
        values={r.value for r in direct}
        if len(values)>1: return ("contradicted",None)
        if direct:
            distinct={r.witness for r in direct}
            return ("verified" if len(distinct)>=2 else "observed",direct[0].value)
        return ("reported",max(valid,key=lambda r:(r.confidence,r.observed,r.id)).value)

def scout_action(danger, has_report, reachable, link_available):
    integer(danger,0,100)
    if danger>=65: return "evade"
    if has_report: return "transmit" if link_available else "return"
    return "observe" if reachable else "replan"

@dataclass(frozen=True)
class Raid:
    id: str
    attacker: str
    defender: str
    territory: str
    attackers: int
    defenders: int
    supply: int
    rate: int
    unit_cost: int = 2
    produced: int = 0
    attacker_losses: int = 0
    defender_losses: int = 0
    wave: int = 0
    source_operational: bool = True
    boss_active: bool = True
    orders: str = "continue"
    order_version: int = 0
    status: str = "active"
    owner: str = ""
    contested_npc: bool = True

    def __post_init__(self):
        for v in (self.attackers,self.defenders,self.supply,self.rate,self.produced,self.attacker_losses,self.defender_losses,self.wave,self.order_version):
            integer(v)
        integer(self.unit_cost,1)
        if not self.owner: object.__setattr__(self,"owner",self.defender)

def resupply(raid, units, stock):
    """Explicit transfer from external inventory; returns remaining stock."""
    integer(units); integer(stock)
    if units>stock or raid.status!="active": raise ValueError("unavailable transfer")
    return replace(raid,supply=raid.supply+units),stock-units

def advance(raid, attacker_losses=0, defender_losses=0):
    """One abstract tick; surviving attackers persist. No fixed final wave."""
    integer(attacker_losses); integer(defender_losses)
    if raid.status!="active": return raid
    newborn=min(raid.rate,raid.supply//raid.unit_cost) if raid.source_operational else 0
    total=raid.attackers+newborn
    if attacker_losses>total or defender_losses>raid.defenders: raise ValueError("impossible losses")
    a=total-attacker_losses; d=raid.defenders-defender_losses
    supply=raid.supply-newborn*raid.unit_cost
    status="active"; owner=raid.owner
    if d==0 and a>0:
        status="captured" if raid.contested_npc else "repelled"
        if raid.contested_npc: owner=raid.attacker
    elif d==0 and a==0:
        status="mutual_depletion"
    elif a==0 and (not raid.source_operational or supply<raid.unit_cost or raid.rate==0):
        status="repelled"
    return replace(raid,attackers=a,defenders=d,supply=supply,produced=raid.produced+newborn,
        attacker_losses=raid.attacker_losses+attacker_losses,defender_losses=raid.defender_losses+defender_losses,
        wave=raid.wave+1,status=status,owner=owner)

def command(raid, archive, tick, morale=80, home_threat=0):
    """Only own delivered evidence can change target-specific orders."""
    integer(tick); integer(morale,0,100); integer(home_threat,0,100)
    if raid.status!="active" or archive.faction!=raid.attacker: return raid
    status,value=archive.assess(raid.defender,"resistance",tick)
    if morale<20: order="withdraw"
    elif home_threat>=80: order="redirect"
    elif status in ("reported","observed","contradicted"): order="verify"
    elif status=="verified" and value=="cold": order="research_cold_compatible"
    elif not raid.boss_active: order="regroup"
    else: order="continue"
    return replace(raid,orders=order,order_version=raid.order_version+int(order!=raid.orders),
        status="withdrawn" if order=="withdraw" else raid.status)

def boss_decision(health, resources, ambition, territorial_threat, knowledge_verified):
    for v in (health,resources,ambition,territorial_threat): integer(v,0,100)
    if health<25: return "recover"
    if territorial_threat>=75 and knowledge_verified: return "defend"
    if territorial_threat>=50: return "scout"
    if resources>=60 and ambition>=70 and knowledge_verified: return "expand"
    return "survey" if ambition>=70 else "maintain"
