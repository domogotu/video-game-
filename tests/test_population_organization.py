import unittest
from simulation.population_organization import *

def member(id,role,age=4,**kw):
    opts=dict(qualified=frozenset({role}),germline=frozenset({"cold","armor"}),learned=frozenset({"sword"}))
    opts.update(kw)
    return Individual(id,"slime","L1",age=age,role=role,**opts)

def colony(**kw):
    args=dict(members=(member("a","Primary Breeder"),member("b","Secondary Breeder"),member("c","Caregiver"),member("d","Attacker"),member("e","Scout"),member("f","Beta",qualified=frozenset({"Beta","Alpha","Bloodline Overseer"}))),food=30,capacity=10,nursery_slots=2)
    args.update(kw)
    return Colony(**args)
def birth(c, id="child", event="birth1", **kw):
    opts=dict(verified_compatibility=True,diversity_cleared=True,allowed_germline={"cold"})
    opts.update(kw)
    return breed(c,event,id,("a","b"),**opts)

class PopulationTests(unittest.TestCase):
    def test_birth(self):
        c=birth(colony())
        self.assertEqual((len(c.members),c.food),(7,25))
        m=c.get("child")
        self.assertEqual((m.parents,m.generation,m.lineage),(("a","b"),1,"L1"))
        self.assertEqual(m.germline,frozenset({"cold"}))
        self.assertFalse(m.learned); self.assertFalse(m.qualified)
    def test_replay_id(self):
        c=birth(colony()); self.assertEqual(birth(c,id="other"),c)
        self.assertEqual(birth(c,event="next"),c)
    def test_compatibility(self):
        c=colony(); self.assertEqual(birth(c,verified_compatibility=False),c)
        self.assertEqual(birth(c,diversity_cleared=False),c)
    def test_capacity(self):
        c=colony(capacity=6); self.assertEqual(birth(c),c)
    def test_nursery(self):
        c=colony(nursery_slots=0); self.assertEqual(birth(c),c)
    def test_no_food(self):
        c=colony(food=4); self.assertEqual(birth(c),c)
    def test_dead_parent(self):
        c=terminal_defeat(colony(),"a"); self.assertEqual(birth(c),c)
    def test_young_parent(self):
        c=colony(); c=c.update(replace(c.get("a"),age=1))
        self.assertEqual(birth(c),c)
    def test_different_species(self):
        c=colony(); c=c.update(replace(c.get("a"),species="other"))
        self.assertEqual(birth(c),c)
    def test_related_parents(self):
        c=colony(); c=c.update(replace(c.get("b"),parents=("a",)))
        self.assertEqual(birth(c),c)
    def test_care_required(self):
        c=terminal_defeat(colony(),"c"); self.assertEqual(birth(c),c)
    def test_maturation(self):
        c=birth(colony()); c=advance(c,2)
        self.assertEqual(c.get("child").role,"Juvenile")
        self.assertEqual(reassign(c,"child","Attacker"),c)
        c=advance(c)
        self.assertEqual(c.get("child").role,"Unassigned")
        self.assertEqual(c.food,22)
        self.assertEqual(reassign(c,"child","Attacker"),c)
    def test_no_care_no_growth(self):
        c=terminal_defeat(birth(colony()),"c")
        self.assertEqual(advance(c,3).get("child").age,0)
    def test_reassignment(self):
        c=colony(); self.assertEqual(reassign(c,"e","Attacker"),c)
        c=c.update(replace(c.get("e"),qualified=frozenset({"Scout","Gatherer"})))
        self.assertEqual(reassign(c,"e","Gatherer").get("e").role,"Gatherer")
    def test_succession(self):
        c=replace(colony(),leader="f")
        self.assertEqual(succeed(c,"leader","d"),c)
        c=terminal_defeat(c,"f"); self.assertEqual(c.leader,"")
        self.assertEqual(succeed(c,"leader","f"),c)
        c=c.update(replace(c.get("d"),qualified=frozenset({"Attacker","Alpha"})))
        self.assertEqual(succeed(c,"leader","d").leader,"d")
    def test_deploy(self):
        c,ids=mobilize(birth(colony()),100)
        self.assertEqual(ids,("d",))
        self.assertEqual(mobilize(c,100)[1],())
        self.assertEqual(len(c.members),7)
    def test_terminal_id(self):
        c=terminal_defeat(birth(colony()),"child")
        self.assertEqual(birth(c,event="new"),c)
    def test_no_birth_on_tick(self):
        c=colony(); self.assertEqual(len(advance(c,10).members),6)

if __name__=="__main__": unittest.main()
