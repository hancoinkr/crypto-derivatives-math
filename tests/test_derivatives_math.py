import unittest
from derivatives_math import (
    normalize_funding_rate,
    isolated_liquidation_price,
    liquidation_cluster_levels,
)


class TestDerivativesMath(unittest.TestCase):
    def test_funding_normalization_1h_vs_8h(self):
        n1 = normalize_funding_rate(0.0000125, 1.0)
        n8 = normalize_funding_rate(0.0001, 8.0)
        self.assertAlmostEqual(n1["per_8h_pct"], n8["per_8h_pct"], places=5)
        self.assertAlmostEqual(n1["annualized_pct"], 10.95, places=2)

    def test_isolated_liquidation_long_and_short(self):
        long_liq = isolated_liquidation_price(100000, 10, "long", 0.004)
        short_liq = isolated_liquidation_price(100000, 10, "short", 0.004)
        self.assertEqual(long_liq, 90400.0)
        self.assertEqual(short_liq, 109600.0)

    def test_cluster_levels(self):
        bands = liquidation_cluster_levels(90000)
        self.assertEqual(len(bands), 5)
        self.assertLess(bands[0]["long_liq"], bands[-1]["long_liq"])


if __name__ == "__main__":
    unittest.main()
