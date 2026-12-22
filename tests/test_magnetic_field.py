import unittest
from dataclasses import replace
from simulation.magnetic_field import Target, quote

class MagneticQuoteTests(unittest.TestCase):
    def setUp(self):
        self.t = Target("ore", 4, 100, 3)
    def test_valid(self):
        self.assertEqual(quote(1, [self.t], 20, 2)["debit"], 9)
    def test_baseline(self):
        self.assertEqual(quote(1, [self.t], 20, baseline=12)["debit"], 12)
    def test_no_response(self):
        with self.assertRaises(ValueError): quote(1, [replace(self.t, response=10)], 20)
    def test_mass(self):
        with self.assertRaises(ValueError): quote(1, [replace(self.t, mass=5)], 20)
    def test_range(self):
        with self.assertRaises(ValueError): quote(1, [replace(self.t, distance=4)], 20)
    def test_duplicate(self):
        with self.assertRaises(ValueError): quote(2, [self.t, self.t], 100)
    def test_permission(self):
        with self.assertRaises(ValueError): quote(1, [replace(self.t, permitted=False)], 20)
    def test_path(self):
        with self.assertRaises(ValueError): quote(1, [replace(self.t, path_clear=False)], 20)
    def test_anchor(self):
        with self.assertRaises(ValueError): quote(1, [replace(self.t, anchored=True)], 20)
    def test_equipped(self):
        with self.assertRaises(ValueError): quote(1, [replace(self.t, living_or_equipped=True)], 20)
    def test_insufficient(self):
        with self.assertRaises(ValueError): quote(1, [self.t], 4)
    def test_pvp(self):
        with self.assertRaises(ValueError): quote(1, [self.t], 20, pvp=True)
        self.assertEqual(quote(1, [replace(self.t, match_prop=True)], 20, pvp=True)["remaining"], 15)
    def test_invalid_numeric(self):
        for v in (False, float("nan"), float("inf"), -1):
            with self.subTest(v=v), self.assertRaises(ValueError): quote(1, [self.t], v)
    def test_slot_limit(self):
        with self.assertRaises(ValueError): quote(1, [self.t, replace(self.t,id="other")], 100)
    def test_duration(self):
        with self.assertRaises(ValueError): quote(1, [self.t], 100, seconds=13)
    def test_lower_response_cost(self):
        self.assertGreater(quote(1, [replace(self.t,response=50)], 20)["debit"], quote(1,[self.t],20)["debit"])

if __name__ == "__main__":
    unittest.main()
