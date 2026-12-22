"""Finite fictional resource and manifestation quote; no real emotion data."""
from dataclasses import dataclass, replace

KINDS=frozenset("fear anger sadness joy courage hope despair curiosity trust affection hatred confusion determination excitement calm".split())
@dataclass(frozen=True)
class Ledger:
    reserve: int=0
    claimed: frozenset=frozenset()

@dataclass(frozen=True)
class Residue:
    event_id: str
    kind: str
    units: int
    expiry: int
    source: str
    consent: bool=False
    self_generated: bool=False

def collect(ledger, residue, tick):
    if not (0<=ledger.reserve<=100 and type(residue.units) is int and residue.units>0 and residue.kind in KINDS and residue.event_id):
        raise ValueError("invalid residue or ledger")
    if (residue.source not in ("ambient_npc","voluntary_game_pool") or
        residue.source=="voluntary_game_pool" and not residue.consent or residue.self_generated or
        residue.event_id in ledger.claimed or tick>=residue.expiry or ledger.reserve>=100):
        return ledger
    yield_units=min(100-ledger.reserve, min(10,residue.units)*7//10)
    if yield_units<=0: return ledger
    return Ledger(ledger.reserve+yield_units,ledger.claimed|{residue.event_id})

def quote_manifestation(tier,reserve,complexity,anchors,seconds,stability,*,alive,authorized,planets=0,living_ship=False,level=26):
    if not (1<=tier<=5 and 0<=reserve<=100 and 1<=complexity<=5 and 1<=anchors and 1<=seconds and 0<=stability<=100):
        raise ValueError("invalid parameters")
    cost=complexity*5+anchors*3+seconds*2
    allowed=(alive and authorized and anchors<=tier and seconds<=12 and stability>=50 and reserve>=cost
             and (tier<5 or (planets>=3 and living_ship and 951<=level<=1050)))
    return {"available":bool(allowed),"cost":cost,"radius_metres":tier*5}
