from __future__ import annotations

from .http import get_json
from ..types import PolymarketSnapshot


# Public gamma endpoint (shape may evolve; parser is defensive)
GAMMA_EVENTS = "https://gamma-api.polymarket.com/events?limit=5&active=true"


def _safe_float(v, default: float = 0.0) -> float:
    try:
        return float(v)
    except (TypeError, ValueError):
        return default


def fetch_polymarket_snapshot() -> PolymarketSnapshot:
    payload = get_json(GAMMA_EVENTS)
    if not isinstance(payload, list) or not payload:
        raise ValueError("unexpected Polymarket payload")

    event = payload[0]
    market_slug = str(event.get("slug", "unknown"))
    markets = event.get("markets", []) or []
    if not markets:
        return PolymarketSnapshot(market_slug=market_slug, yes_price=0.5, no_price=0.5, liquidity=0.0)

    m0 = markets[0]
    yes = _safe_float(m0.get("outcomePrices", [0.5, 0.5])[0], 0.5)
    no = _safe_float(m0.get("outcomePrices", [0.5, 0.5])[1], 0.5)
    liq = _safe_float(m0.get("liquidity"), 0.0)
    return PolymarketSnapshot(market_slug=market_slug, yes_price=yes, no_price=no, liquidity=liq)
