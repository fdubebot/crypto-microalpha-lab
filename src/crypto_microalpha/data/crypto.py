from __future__ import annotations

from .http import get_json
from ..types import MarketSnapshot


BINANCE_TICKER = "https://api.binance.com/api/v3/ticker/bookTicker?symbol={symbol}"


def fetch_binance_snapshot(symbol: str = "BTCUSDT") -> MarketSnapshot:
    payload = get_json(BINANCE_TICKER.format(symbol=symbol.upper()))
    bid = float(payload["bidPrice"])
    ask = float(payload["askPrice"])
    bid_qty = float(payload["bidQty"])
    ask_qty = float(payload["askQty"])
    mid = (bid + ask) / 2.0
    imb = 0.0
    denom = bid_qty + ask_qty
    if denom > 0:
        imb = (bid_qty - ask_qty) / denom
    spread = max(ask - bid, 0.0)
    vol_hint = spread / mid if mid > 0 else 0.0
    return MarketSnapshot(
        symbol=symbol.upper(),
        last_price=mid,
        bid_ask_imbalance=imb,
        volatility_hint=vol_hint,
    )
