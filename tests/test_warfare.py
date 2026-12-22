import unittest
from dataclasses import replace
from simulation.warfare import *

def raid(**kw):
    defaults=dict(id="raid-1",attacker="hive",defender="fort",territory="region",attackers=10,defenders=20,supply=100,rate=5)
    defaults.update(kw)
    return Raid(**defaults)
def report(id="a", witness="scout-a", faction="hive", value="cold", direct=True):
    return Report(id,faction,witness,"fort","resistance",value,0,2,10,90,direct)

class WarfareTests(unittest.TestCase):
    def test_wave_conservation(self):
        r=advance(raid(),3,2)
        self.assertEqual((r.attackers,r.defenders,r.supply,r.produced,r.attacker_losses),(12,18,90,5,3))
    def test_indefinite_resupply(self):
        r=raid(); stock=2000
        for i in range(100):
            r,stock=resupply(r,10,stock)
            r=advance(r,5,0)
        self.assertEqual((r.wave,r.attackers,r.status,stock),(100,10,"active",1000))
    def test_stop_source_not_army(self):
        r=advance(replace(raid(),source_operational=False))
        self.assertEqual((r.attackers,r.produced,r.supply),(10,0,100))
    def test_exhaustion(self):
        r=advance(raid(supply=1,attackers=2),2)
        self.assertEqual(r.status,"repelled")
    def test_invalid_losses(self):
        with self.assertRaises(ValueError): advance(raid(),999)
    def test_capture(self):
        r=advance(raid(),0,20)
        self.assertEqual((r.status,r.owner),("captured","hive"))
        self.assertEqual(advance(r),r)
    def test_protected_property(self):
        r=advance(raid(contested_npc=False),0,20)
        self.assertEqual(r.owner,"fort")
    def test_inactive_boss(self):
        r=advance(raid(boss_active=False))
        self.assertEqual(r.produced,5)
    def test_supply_transfer(self):
        r,stock=resupply(raid(),5,7)
        self.assertEqual((r.supply,stock),(105,2))
        with self.assertRaises(ValueError): resupply(r,3,2)
    def test_scout(self):
        self.assertEqual(scout_action(90,True,True,True),"evade")
        self.assertEqual(scout_action(0,True,True,False),"return")
        self.assertEqual(scout_action(0,False,False,True),"replan")
    def test_delay_and_isolation(self):
        a=Archive("hive")
        self.assertEqual(a.receive(report(),1),a)
        self.assertEqual(a.receive(report(faction="other"),2),a)
        self.assertEqual(a.receive(report(),10),a)
    def test_independent_verification(self):
        a=Archive("hive").receive(report(),2)
        self.assertEqual(a.receive(report(),2),a)
        a=a.receive(report("b"),2)
        self.assertEqual(a.assess("fort","resistance",2)[0],"observed")
        a=a.receive(report("c","scout-b"),2)
        self.assertEqual(a.assess("fort","resistance",2),("verified","cold"))
        self.assertEqual(a.assess("fort","resistance",10)[0],"outdated")
    def test_relay_not_independent(self):
        a=Archive("hive").receive(report(),2).receive(report("b","relay",direct=False),2)
        self.assertEqual(a.assess("fort","resistance",2)[0],"observed")
    def test_conflict(self):
        a=Archive("hive").receive(report(),2).receive(report("b","scout-b",value="heat"),2)
        self.assertEqual(a.assess("fort","resistance",2)[0],"contradicted")
    def test_mid_raid(self):
        r=advance(raid())
        a=Archive("hive").receive(report(),2)
        r=command(r,a,2)
        self.assertEqual(r.orders,"verify")
        a=a.receive(report("b","scout-b"),2)
        n=command(r,a,2)
        self.assertEqual((n.orders,n.order_version,n.wave,n.attackers),("research_cold_compatible",2,r.wave,r.attackers))
        self.assertEqual(command(n,a,2),n)
    def test_boss(self):
        self.assertEqual(boss_decision(90,80,85,25,False),"survey")
        self.assertEqual(boss_decision(90,80,85,25,True),"expand")
        self.assertEqual(boss_decision(90,80,85,80,True),"defend")
    def test_withdrawal(self):
        self.assertEqual(command(raid(),Archive("hive"),0,morale=10).status,"withdrawn")

if __name__=="__main__": unittest.main()
