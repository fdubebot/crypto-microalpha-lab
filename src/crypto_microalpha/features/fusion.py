from __future__ import annotations

from ..types import FeatureVector, MarketSnapshot, PolymarketSnapshot


def build_features(mkt: MarketSnapshot, poly: PolymarketSnapshot, prev_price: float | None = None) -> FeatureVector:
    momentum = 0.0
    if prev_price and prev_price > 0:
        momentum = (mkt.last_price - prev_price) / prev_price

    sentiment = poly.yes_price - poly.no_price
    cross_sentiment_gap = sentiment - mkt.bid_ask_imbalance
    liquidity_pressure = (poly.liquidity / 1_000_000.0) * (1.0 + abs(sentiment))
    vol_pressure = mkt.volatility_hint * (1.0 + abs(mkt.bid_ask_imbalance))
    return FeatureVector(
        momentum=momentum,
        cross_sentiment_gap=cross_sentiment_gap,
        liquidity_pressure=liquidity_pressure,
        vol_pressure=vol_pressure,
    )
