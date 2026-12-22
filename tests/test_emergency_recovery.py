import unittest
from dataclasses import replace
from simulation.emergency_recovery import *
from simulation.population_organization import Individual, breed, terminal_defeat, succeed

def member(id,role,age=4,**kw):
    return Individual(id,"slime","L",age=age,role=role,qualified=frozenset({role}),**kw)

def source():
    return Colony((member("queen","Primary Breeder"),member("b","Secondary Breeder"),
                   member("care","Caregiver"),member("child","Juvenile",age=1),
                   member("alpha","Alpha"),member("dead","Scout",alive=False)),40,20,5,
                  leader="alpha",reproductive_leader="queen")
def refuge(): return Colony((),2,10,3)
def habitat(id="safe",value=80,**kw):
    opts=dict(accessible=True,compatible=True,verified=True,expires=10,authorized=True)
    opts.update(kw)
    return Habitat(id,tuple((k,value) for k in HABITAT_FACTORS),**opts)
def move(src=None,dst=None,**kw):
    opts=dict(event_id="escape1",leader_id="queen",roster=("queen","b","care","child"),
              willing_adults={"queen","b","care"},authorized_dependents={"child"},
              habitat=habitat(),tick=0,food_to_carry=10,travel_food=3)
    opts.update(kw)
    return evacuate(src or source(),dst or refuge(),**opts)

class RecoveryTests(unittest.TestCase):
    def test_risk(self):
        x={k:0 for k in RISK_FACTORS}
        self.assertEqual(assess_risk(x),(0,"stable"))
        x["nursery_threat"]=80
        self.assertEqual(assess_risk(x)[1],"critical")
    def test_habitat(self):
        self.assertEqual(select_habitat([habitat("bad",100,compatible=False),habitat("good",80)],0),"good")
        self.assertIsNone(habitat_score(habitat(expires=0),0))
        self.assertIsNone(habitat_score(habitat(verified=False),0))
        self.assertIsNone(habitat_score(habitat(authorized=False),0))
    def test_nursery_cannot_be_averaged(self):
        h=habitat(); h=replace(h,factors=tuple((k,0 if k=="nursery" else v) for k,v in h.factors))
        self.assertIsNone(habitat_score(h,0,True))
        self.assertIsNotNone(habitat_score(h,0,False))
    def test_conservation(self):
        a,b=source(),refuge()
        r=move(a,b)
        self.assertEqual(r.reason,"arrived")
        self.assertEqual(len(r.moved),4)
        self.assertEqual(len(r.origin.members)+len(r.destination.members),len(a.members)+len(b.members))
        self.assertEqual(r.origin.food+r.destination.food+r.food_spent,a.food+b.food)
        self.assertEqual(r.destination.get("child"),a.get("child"))
        self.assertEqual(r.origin.leader,"alpha")
        self.assertEqual(r.destination.reproductive_leader,"queen")
        self.assertIsNone(r.origin.get("queen"))
    def test_replay(self):
        r=move()
        self.assertEqual(move(r.origin,r.destination).reason,"replay")
    def test_no_dead(self):
        self.assertEqual(move(roster=("queen","dead"),willing_adults={"queen","dead"}).reason,"unavailable survivor")
    def test_unwilling(self):
        self.assertEqual(move(willing_adults={"queen","care"}).reason,"unwilling adult")
    def test_dependent_authority(self):
        self.assertEqual(move(authorized_dependents=set()).reason,"unauthorized dependent")
    def test_care(self):
        self.assertEqual(move(roster=("queen","b","child")).reason,"missing care")
    def test_capacity(self):
        self.assertEqual(move(dst=replace(refuge(),capacity=3)).reason,"refuge capacity")
    def test_supplies(self):
        self.assertEqual(move(food_to_carry=39,travel_food=3).reason,"insufficient food")
    def test_leader_loss(self):
        c=terminal_defeat(source(),"queen")
        self.assertEqual(move(src=c).reason,"no eligible reproductive leader")
        b=c.get("b"); c=c.update(replace(b,qualified=b.qualified|{"Bloodline Overseer"}))
        c=succeed(c,"reproductive_leader","b")
        self.assertEqual(move(src=c,leader_id="b",roster=("b","care","child")).reason,"arrived")
    def test_duplicate_identity(self):
        d=replace(refuge(),members=(member("dead","Scout"),))
        self.assertEqual(move(dst=d).reason,"duplicate identity")
    def test_allied_office(self):
        d=replace(refuge(),members=(member("ally","Primary Breeder"),),reproductive_leader="ally")
        self.assertEqual(move(dst=d).destination.reproductive_leader,"ally")
    def test_recovery_is_new_birth_not_respawn(self):
        r=move()
        self.assertEqual(set(reproductive_candidates(r.destination,"L")),{"queen","b"})
        c=breed(r.destination,"newbirth","newchild",("queen","b"),verified_compatibility=True,diversity_cleared=True,allowed_germline=set())
        self.assertEqual(len(c.members),5)
        self.assertEqual(c.get("newchild").parents,("queen","b"))
        self.assertEqual(c.get("newchild").generation,1)
    def test_lone_survivor_no_dual_parent_birth(self):
        r=move(roster=("queen",))
        self.assertEqual(r.reason,"arrived")
        c=breed(r.destination,"birth","baby",("queen","queen"),verified_compatibility=True,diversity_cleared=True,allowed_germline=set())
        self.assertEqual(c,r.destination)

if __name__=="__main__": unittest.main()
