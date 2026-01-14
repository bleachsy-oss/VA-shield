import unittest
from datetime import datetime, timedelta
import app

class TestBiweeklyLogic(unittest.TestCase):
    def test_is_thursday(self):
        dt = datetime(2026, 1, 15)
        self.assertTrue(app.is_thursday(dt))
        dt2 = datetime(2026, 1, 14)
        self.assertFalse(app.is_thursday(dt2))

    def test_week_key(self):
        dt = datetime(2026, 1, 14)
        key = app.week_key(dt)
        self.assertRegex(key, r"^\d{4}-\d{1,2}$")

    def test_is_biweekly_ok(self):
        now = datetime(2026, 1, 14)
        last = (now - timedelta(days=7)).strftime("%Y-%m-%d %H:%M:%S")
        self.assertFalse(app.is_biweekly_ok(last, now))
        last2 = (now - timedelta(days=14)).strftime("%Y-%m-%d %H:%M:%S")
        self.assertTrue(app.is_biweekly_ok(last2, now))
        self.assertTrue(app.is_biweekly_ok(None, now))
        self.assertTrue(app.is_biweekly_ok("invalid", now))

    def test_per_cycle_target(self):
        monthly = 1000
        self.assertAlmostEqual(app.per_cycle_target(monthly), monthly * 12 / 26)

    def test_calculate_va_investment(self):
        inv = app.calculate_va_investment(900, 1000, 80)
        self.assertEqual(inv, 80)
        inv2 = app.calculate_va_investment(980, 1000, 80)
        self.assertEqual(inv2, 20)
        inv3 = app.calculate_va_investment(1000, 1000, 80)
        self.assertEqual(inv3, 0)

if __name__ == "__main__":
    unittest.main()
