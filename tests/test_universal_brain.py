import unittest
from dataclasses import replace
from simulation.universal_brain import *

class UniversalBrainTests(unittest.TestCase):
    def test_schema(self):
        self.assertEqual((len(CATEGORIES),len(TRAITS)),(20,30))
        self.assertEqual(len(DATA["occupations"]),66)
        for role in DATA["occupations"]:
            b=initialize("npc",role)
            self.assertEqual(set(dict(b.traits)),set(TRAITS))
            self.assertEqual(set(dict(b.proficiency)),set(CATEGORIES))
            self.assertEqual(tuple(x.category for x in evaluate(b,Context(frozenset(CATEGORIES)))),CATEGORIES)
    def test_same_gates_all_roles(self):
        ctx=Context(frozenset({"scouting","healing","self-preservation"}))
        for role in DATA["occupations"]:
            self.assertEqual({x.category for x in evaluate(initialize("x",role),ctx) if x.eligible},ctx.eligible)
    def test_role_bias(self):
        ctx=Context(frozenset(CATEGORIES))
        s={x.category:x.score for x in evaluate(initialize("a","Scout"),ctx)}
        h={x.category:x.score for x in evaluate(initialize("b","Hunter"),ctx)}
        self.assertGreater(s["scouting"],h["scouting"])
        self.assertGreater(h["hunting"],s["hunting"])
    def test_scout_heals(self):
        ctx=Context(frozenset(CATEGORIES),ally_injury=100)
        self.assertEqual(choose(initialize("x","Scout"),ctx),"healing")
    def test_attacker_explores(self):
        ctx=Context(frozenset({"scouting","attack"}),novelty=100)
        self.assertEqual(choose(initialize("x","Attacker",{"curiosity":100}),ctx),"scouting")
    def test_danger_overrides_order(self):
        ctx=Context(frozenset({"attack","self-preservation"}),danger=100,injury=75,order="attack",order_trust=100)
        self.assertEqual(choose(initialize("x","Attacker"),ctx),"self-preservation")
    def test_worker_can_lead(self):
        self.assertEqual(choose(initialize("x","Gatherer"),Context(frozenset({"leadership"}))),"leadership")
    def test_prerequisites(self):
        b=initialize("x","Alpha")
        self.assertEqual(choose(b,Context(frozenset({"migration"}))),"migration")
        self.assertFalse(next(c.eligible for c in evaluate(b,Context(frozenset({"migration"}))) if c.category=="reproduction"))
    def test_immature(self):
        c=Context(frozenset({"reproduction","attack","learning"}),mature=False)
        self.assertEqual(choose(initialize("x","Primary Breeder"),c),"learning")
    def test_learning(self):
        b=initialize("x","Scout"); n=learn(b,"healing","event1",True)
        self.assertEqual(dict(n.proficiency)["healing"],2)
        self.assertEqual(dict(n.proficiency)["scouting"],0)
        self.assertEqual(learn(n,"healing","event1",True),n)
    def test_dead(self):
        b=replace(initialize("x","Alpha"),alive=False)
        self.assertEqual(choose(b,Context(frozenset(CATEGORIES))),"idle")
        self.assertEqual(learn(b,"scouting","event1",True),b)
    def test_no_action(self):
        self.assertEqual(choose(initialize("x","Hunter"),Context(frozenset())),"idle")
    def test_negotiation(self):
        c=Context(frozenset({"attack","negotiation"}),peace_offer=100)
        self.assertEqual(choose(initialize("x","Attacker"),c),"negotiation")
    def test_validate(self):
        with self.assertRaises(ValueError): initialize("x","Scout",{"fear":101})
        with self.assertRaises(ValueError): Context(frozenset({"invented"}))
        with self.assertRaises(ValueError): Context(frozenset(),danger=True)

if __name__=="__main__": unittest.main()
