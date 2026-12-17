"""Tests for the trip bill splitter.

Run the fixed version:   python3 test_split_bill.py
Run the buggy version:   SPLIT_MODULE=v1_original python3 test_split_bill.py
"""
import importlib
import os
import unittest
from decimal import Decimal

split_bill = importlib.import_module(os.environ.get("SPLIT_MODULE", "split_bill")).split_bill


def paise(x):
    """Convert a rupee amount (int, float or Decimal) to whole paise."""
    return int((Decimal(str(x)) * 100).to_integral_value())


def assert_fully_settled(test, expenses, result):
    """Invariants any correct answer must satisfy."""
    # 1. Balances must add up to zero: money is neither created nor lost.
    test.assertEqual(sum(paise(b) for b in result["balances"].values()), 0,
                     "balances do not sum to zero")
    # 2. Applying every transfer must bring each person's balance to zero.
    left = {n: paise(b) for n, b in result["balances"].items()}
    for payer, receiver, amount in result["transfers"]:
        left[payer] += paise(amount)
        left[receiver] -= paise(amount)
    test.assertEqual(set(left.values()), {0}, f"unsettled after transfers: {left}")


class SplitBillTests(unittest.TestCase):
    def test_pondicherry_trip(self):
        # Hari 5000 food, Hussain 10000 rooms, Harish 12000 travel -> 27000 total, 9000 each
        e = {"Hari": 5000, "Hussain": 10000, "Harish": 12000}
        r = split_bill(e)
        self.assertEqual(paise(r["total"]), 27000 * 100)
        self.assertEqual(paise(r["balances"]["Hari"]), -4000 * 100)
        self.assertEqual(paise(r["balances"]["Hussain"]), 1000 * 100)
        self.assertEqual(paise(r["balances"]["Harish"]), 3000 * 100)
        self.assertCountEqual(
            [(a, b, paise(c)) for a, b, c in r["transfers"]],
            [("Hari", "Harish", 3000 * 100), ("Hari", "Hussain", 1000 * 100)],
        )
        assert_fully_settled(self, e, r)

    def test_amount_that_does_not_divide_evenly(self):
        # 100 / 3 = 33.333... -> the extra paisa must go to someone, not vanish.
        e = {"A": 100, "B": 0, "C": 0}
        assert_fully_settled(self, e, split_bill(e))

    def test_float_amounts(self):
        e = {"A": 0.10, "B": 0.20, "C": 0}
        assert_fully_settled(self, e, split_bill(e))

    def test_everyone_paid_the_same(self):
        r = split_bill({"A": 500, "B": 500})
        self.assertEqual(r["transfers"], [])

    def test_bad_input(self):
        with self.assertRaises(ValueError):
            split_bill({})
        with self.assertRaises(ValueError):
            split_bill({"A": -5, "B": 10})


if __name__ == "__main__":
    unittest.main(verbosity=2)
