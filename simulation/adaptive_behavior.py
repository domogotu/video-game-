"""Standalone deterministic fictional NPC model; not live AI."""
from dataclasses import dataclass, replace
import json
from pathlib import Path

RULES = json.loads((Path(__file__).resolve().parents[1]/"data/behavior/rules.json").read_text())
def clamp(n): return max(0, min(100, n))
@dataclass(frozen=True)
class Mind:
    fear: int = 0
    courage: int = 30
    training: int = 25
    aggression: int = 30
    morale: int = 80
    emotional: bool = True
    seen: frozenset = frozenset()
    familiarity: tuple = ()
    hazard: int = 0

def band(fear):
    return next(label for label, floor in reversed(RULES["thresholds"]) if clamp(fear)>=floor)

def observe(mind, event_id, event, confidence=100, witnessed=False, communicated=False):
    if not event_id or event not in RULES["events"] or not 0<=confidence<=100:
        raise ValueError("invalid evidence")
    if not (witnessed or communicated) or event_id in mind.seen or confidence==0:
        return mind
    known=dict(mind.familiarity)
    repetitions=known.get(event,0)
    known[event]=min(5,repetitions+1)
    novelty=max(.25, 1-.18*repetitions)
    pressure=round(RULES["events"][event]*confidence/100*novelty*
                   (1-.35*mind.courage/100-.25*mind.training/100))
    changes=dict(seen=mind.seen|{event_id}, familiarity=tuple(sorted(known.items())))
    if not mind.emotional:
        return replace(mind,hazard=clamp(mind.hazard+pressure),**changes)
    return replace(mind,fear=clamp(mind.fear+pressure),morale=clamp(mind.morale-pressure//2),**changes)

def recover(mind, safe=False, reassurance=False):
    if not safe and not reassurance: return mind
    amount=12 if safe else 5
    return replace(mind,fear=clamp(mind.fear-amount),hazard=clamp(mind.hazard-amount),morale=clamp(mind.morale+amount//2))

def decide(mind, exit_available, can_surrender, allied, defending=False):
    pressure=mind.fear if mind.emotional else mind.hazard
    if defending and allied: return "defend"
    if pressure>=75:
        if mind.aggression>=80: return "fight"
        if exit_available: return "flight"
        if can_surrender: return "surrender"
        return "freeze" if mind.emotional else "defend"
    if pressure>=45 and allied and mind.morale<50: return "regroup"
    return "investigate" if 15<=pressure<45 else "fight" if pressure>=45 else "routine"

def combat_factors(mind):
    # Aggressive fear response can increase attack pressure, not all performance.
    f=mind.fear/100 if mind.emotional else mind.hazard/100
    return {"accuracy":round(1-.35*f,3),"concentration":round(1-.45*f,3),
            "stamina_cost":round(1+.3*f,3),"attack_pressure":round(1+(.25 if mind.aggression>=80 else -.2)*f,3)}

def squad_morale(members, leader_present, communication, reinforcements=False):
    if not members: return 0
    value=sum(m.morale for m in members)/len(members)
    return clamp(round(value+(8 if leader_present else -12)+(5 if communication else -8)+(10 if reinforcements else 0)))

def detect(channel, unlocked, signal, masking, attenuation, distance, max_range, *,
           moving=True, emotional=True, blocked=False):
    if channel not in RULES["sensoryModes"] or max_range<=0 or distance<0 or any(not 0<=n<=100 for n in (signal,masking,attenuation)):
        raise ValueError("invalid sensor input")
    if channel not in unlocked or blocked or distance>=max_range: return 0
    if channel=="motion" and not moving or channel=="emotional" and not emotional: return 0
    return round(signal*(1-masking/100)*(1-attenuation/100)*(1-distance/max_range))
