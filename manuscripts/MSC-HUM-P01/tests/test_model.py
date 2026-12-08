import sys
import unittest
from fractions import Fraction as F
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
from model import decisions, score, world


class ModelTest(unittest.TestCase):
    prior = (F(1, 3), F(1, 4), F(1, 5))

    def test_world_and_collision(self):
        rows = list(world(self.prior, F(4, 5)))
        self.assertEqual(len(rows), 16)
        self.assertEqual(sum(mass for _, _, _, mass in rows), 1)
        self.assertEqual({m for l, m, _, mass in rows if l == 0 and mass}, {0, 1})

    def test_uninformative_does_not_buy(self):
        accuracy = F(1, 2)
        plans = decisions(self.prior, accuracy, F(7), F(0))
        self.assertTrue(all(not buy for _, _, buy in plans.values()))

    def test_perfect_and_free(self):
        states = list(world(self.prior, F(1)))
        plans = decisions(self.prior, F(1), F(7), F(0))
        cost, _, miss, false = score(states, plans, F(7), F(0))["selective"]
        self.assertEqual((cost, miss, false), (0, 0, 0))

    def test_exact_oracle_uses_independent_tree_enumeration(self):
        acc, mcost, price = F(3, 4), F(7), F(1, 8)
        rows = list(world(self.prior, acc))
        plans = decisions(self.prior, acc, mcost, price)
        oracle = F(0)
        for balance in range(-1, 3):
            values = []
            for buy in (0, 1):
                for alarms in product((0, 1), repeat=2 if buy else 1):
                    loss = F(0)
                    for l, m, y, w in rows:
                        if l != balance:
                            continue
                        action = alarms[y if buy else 0]
                        loss += w * (buy * price + m * (1 - action) * mcost + (1 - m) * action)
                    values.append(loss)
            oracle += min(values)
        result = score(rows, plans, mcost, price)
        self.assertEqual(result["selective"][0], oracle)
        self.assertLessEqual(oracle, min(result["balance"][0], result["always_read"][0]))

    def test_signal_is_not_used_when_not_purchased(self):
        acc = F(4, 5)
        rows = list(world(self.prior, acc))
        plans = decisions(self.prior, acc, F(7), F(100))
        result = score(rows, plans, F(7), F(100))
        self.assertEqual(result["selective"], result["balance"])
        self.assertEqual(result["balance"][1], 0)
