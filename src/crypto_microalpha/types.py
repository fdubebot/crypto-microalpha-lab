from dataclasses import dataclass


@dataclass
class MarketSnapshot:
    symbol: str
    last_price: float
    bid_ask_imbalance: float
    volatility_hint: float


@dataclass
class PolymarketSnapshot:
    market_slug: str
    yes_price: float
    no_price: float
    liquidity: float


@dataclass
class FeatureVector:
    momentum: float
    cross_sentiment_gap: float
    liquidity_pressure: float
    vol_pressure: float
