import unittest
from simulation.adaptive_behavior import *
from simulation.emotional_resonance import *

class BehaviorTests(unittest.TestCase):
    def test_thresholds(self):
        for i,label in [(0,"calm"),(14,"calm"),(15,"suspicious"),(30,"alert"),(45,"nervous"),(60,"afraid"),(75,"terrified"),(90,"breakdown"),(100,"breakdown")]:
            self.assertEqual(band(i),label)
    def test_no_omniscience(self):
        self.assertEqual(observe(Mind(),"a","cosmic"),Mind())
    def test_evidence_dedup(self):
        m=observe(Mind(),"a","cosmic",witnessed=True)
        self.assertGreater(m.fear,0)
        self.assertEqual(observe(m,"a","cosmic",communicated=True),m)
    def test_familiarity(self):
        m=observe(Mind(),"a","transformation",witnessed=True)
        n=observe(m,"b","transformation",witnessed=True)
        self.assertLess(n.fear-m.fear,m.fear)
    def test_training(self):
        self.assertLess(observe(Mind(courage=100,training=100),"a","cosmic",witnessed=True).fear,observe(Mind(courage=0,training=0),"a","cosmic",witnessed=True).fear)
    def test_machine(self):
        m=observe(Mind(emotional=False),"a","cosmic",witnessed=True)
        self.assertEqual(m.fear,0); self.assertGreater(m.hazard,0)
    def test_recovery(self):
        m=Mind(fear=80)
        self.assertEqual(recover(m),m); self.assertEqual(recover(m,safe=True).fear,68)
    def test_actions(self):
        m=Mind(fear=90)
        self.assertEqual(decide(m,True,True,False),"flight")
        self.assertEqual(decide(m,False,True,False),"surrender")
        self.assertEqual(decide(m,False,False,False),"freeze")
        self.assertEqual(decide(Mind(fear=90,aggression=95),True,True,False),"fight")
    def test_squad(self):
        self.assertGreater(squad_morale([Mind()],True,True),squad_morale([Mind()],False,False))
        self.assertEqual(squad_morale([],True,True),0)
    def test_factors(self):
        self.assertGreater(combat_factors(Mind(fear=90,aggression=90))["attack_pressure"],1)
        self.assertLess(combat_factors(Mind(fear=90))["accuracy"],1)
    def test_detection(self):
        self.assertEqual(detect("motion",{"motion"},100,0,0,1,10,moving=False),0)
        self.assertEqual(detect("emotional",{"emotional"},100,0,0,1,10,emotional=False),0)
        self.assertEqual(detect("thermal",{"chemical"},100,0,0,1,10),0)
        self.assertGreater(detect("chemical",{"chemical"},100,0,0,1,10),0)
        self.assertEqual(detect("thermal",{"thermal"},100,100,0,1,10),0)
        self.assertEqual(detect("chemical",{"chemical"},100,0,0,1,10,blocked=True),0)
    def test_residue(self):
        r=Residue("a","fear",10,10,"ambient_npc")
        l=collect(Ledger(),r,0)
        self.assertEqual(l.reserve,7)
        self.assertEqual(collect(l,r,0),l)
        self.assertEqual(collect(Ledger(),r,10),Ledger())
        self.assertEqual(collect(Ledger(99),r,0).reserve,100)
    def test_reject_loop(self):
        self.assertEqual(collect(Ledger(),Residue("a","fear",10,10,"ambient_npc",self_generated=True),0),Ledger())
        self.assertEqual(collect(Ledger(),Residue("a","fear",10,10,"voluntary_game_pool"),0),Ledger())
    def test_manifest(self):
        opts=dict(alive=True,authorized=True)
        self.assertTrue(quote_manifestation(2,100,2,2,5,80,**opts)["available"])
        self.assertFalse(quote_manifestation(2,10,2,2,5,80,**opts)["available"])
        self.assertFalse(quote_manifestation(2,100,2,3,5,80,**opts)["available"])
        self.assertFalse(quote_manifestation(5,100,2,2,5,80,**opts)["available"])
        self.assertTrue(quote_manifestation(5,100,2,2,5,80,planets=3,living_ship=True,level=951,**opts)["available"])
        self.assertFalse(quote_manifestation(2,100,2,2,5,80,alive=False,authorized=True)["available"])

if __name__=="__main__": unittest.main()
