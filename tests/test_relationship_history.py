import unittest
from simulation.relationship_history import *

def world(): return History((Actor("a"),Actor("b"),Actor("c"),Actor("f1","faction"),Actor("f2","faction")))
def ev(id="e",kind="conflict",observer="a",subject="b",tick=1,**kw): return Event(id,observer,subject,kind,tick,**kw)

class HistoryTests(unittest.TestCase):
    def test_direct_asymmetric(self):
        h=observe(world(),ev())
        self.assertEqual(h.edge("a","b").grievance,16)
        self.assertEqual(h.edge("b","a").grievance,0)
        self.assertTrue(recognition(h,"a","b"))
        self.assertFalse(recognition(h,"b","a"))
    def test_duplicate(self):
        h=observe(world(),ev())
        self.assertEqual(observe(h,ev()),h)
    def test_rivalry_and_reconciliation(self):
        h=world()
        for i in range(4): h=observe(h,ev(str(i),"conflict",tick=i))
        self.assertEqual(relationship(h.edge("a","b")),"rivalry")
        for i in range(4,8): h=observe(h,ev(str(i),"reconcile",tick=i))
        self.assertEqual(h.edge("a","b").grievance,0)
        self.assertNotEqual(relationship(h.edge("a","b")),"rivalry")
    def test_friendship(self):
        h=observe(world(),ev("1","aid"))
        h=observe(h,ev("2","aid",tick=2))
        self.assertEqual(relationship(h.edge("a","b")),"friendship")
    def test_report_is_not_encounter(self):
        h=world(); e=ev(source="reported",origin="original",confidence=80)
        self.assertEqual(observe(h,e),h)
        h=observe(h,e,delivered=True)
        self.assertFalse(recognition(h,"a","b")); self.assertEqual(h.edge("a","b").grievance,0)
        self.assertEqual(observe(h,ev("relay",source="reported",origin="original"),delivered=True),h)
    def test_lore_not_inheriting_grudge(self):
        h=observe(world(),ev())
        h=observe(h,ev("hist",observer="c",source="historical",origin="e"),delivered=True)
        self.assertFalse(recognition(h,"c","b"))
        self.assertEqual(h.edge("c","b").grievance,0)
    def test_faction_relation(self):
        h=observe(world(),ev(observer="f1",subject="f2"))
        self.assertEqual(h.edge("f1","f2").grievance,16)
    def test_terminal(self):
        h=terminal_defeat(observe(world(),ev()),"a")
        self.assertEqual(observe(h,ev("other",tick=2)),h)
        self.assertEqual(terminal_defeat(h,"a"),h)
        self.assertTrue(recognition(h,"a","b"))
    def test_decay_idempotent(self):
        h=observe(world(),ev(tick=0)); h=calm(h,"a","b",10)
        self.assertEqual(h.edge("a","b").grievance,14)
        self.assertEqual(calm(h,"a","b",10),h)
    def test_promotion(self):
        h=observe(world(),ev(kind="achievement",observer="b",subject="a"))
        self.assertTrue(promotion_eligible(h,"a","b",vacancy=True,qualified=True,permission=True))
        self.assertFalse(promotion_eligible(h,"a","b",vacancy=False,qualified=True,permission=True))
        self.assertFalse(promotion_eligible(h,"c","b",vacancy=True,qualified=True,permission=True))
    def test_invalid(self):
        with self.assertRaises(ValueError): ev(source="reported")
        with self.assertRaises(ValueError): ev(confidence=101)
        with self.assertRaises(ValueError): History((Actor("a"),Actor("a")))
    def test_unknown(self):
        h=world(); self.assertEqual(observe(h,ev(subject="unknown")),h)
    def test_stale_event(self):
        h=observe(world(),ev(tick=10))
        self.assertEqual(observe(h,ev("old",tick=2)),h)

if __name__=="__main__": unittest.main()
