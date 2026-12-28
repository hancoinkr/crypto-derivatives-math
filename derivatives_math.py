"""Open-source crypto perpetual futures math helpers.

Zero external dependencies. Covers 8-hour & annualized funding normalization,
isolated-margin liquidation distance estimation, and long/short skew metrics.
Live real-time dashboards: https://bitcoinkevin.com/ko/tools/bitcoin-liquidation-map-live/
"""
from __future__ import annotations


def normalize_funding_rate(rate_decimal: float, interval_hours: float) -> dict:
    """Normalize any exchange funding interval (1h, 4h, 8h) to 8h and annualized %."""
    if interval_hours <= 0:
        raise ValueError("interval_hours must be positive")
    per_8h = rate_decimal * (8.0 / interval_hours)
    annualized = rate_decimal * (24.0 / interval_hours) * 365.0
    return {
        "raw_pct": round(rate_decimal * 100.0, 6),
        "interval_hours": interval_hours,
        "per_8h_pct": round(per_8h * 100.0, 6),
        "annualized_pct": round(annualized * 100.0, 4),
    }


def isolated_liquidation_price(
    entry_price: float,
    leverage: float,
    side: str = "long",
    maintenance_margin_rate: float = 0.004,
) -> float:
    """Estimate isolated-margin perpetual liquidation price."""
    if entry_price <= 0 or leverage < 1:
        raise ValueError("entry_price must be positive and leverage >= 1")
    side_l = side.lower()
    if side_l == "long":
        liq = entry_price * (1.0 - (1.0 / leverage) + maintenance_margin_rate)
    elif side_l == "short":
        liq = entry_price * (1.0 + (1.0 / leverage) - maintenance_margin_rate)
    else:
        raise ValueError("side must be 'long' or 'short'")
    return round(max(0.0, liq), 2)


def liquidation_cluster_levels(
    spot_price: float,
    leverages: tuple[int, ...] = (5, 10, 25, 50, 100),
    maintenance_margin_rate: float = 0.004,
) -> list[dict]:
    """Generate theoretical long/short liquidation distance bands around spot."""
    bands = []
    for lev in leverages:
        bands.append({
            "leverage": lev,
            "long_liq": isolated_liquidation_price(spot_price, lev, "long", maintenance_margin_rate),
            "short_liq": isolated_liquidation_price(spot_price, lev, "short", maintenance_margin_rate),
        })
    return bands
