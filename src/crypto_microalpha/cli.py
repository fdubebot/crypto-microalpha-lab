from __future__ import annotations

import argparse
import random

from .ai.regime import OnlineLogisticRegimeModel
from .backtest.engine import run_backtest
from .data.crypto import fetch_binance_snapshot
from .data.polymarket import fetch_polymarket_snapshot
from .features.fusion import build_features
from .strategy.signal import target_position


def _synthetic_price_path(steps: int, seed: int = 7) -> list[float]:
    random.seed(seed)
    p = 50_000.0
    out = []
    for _ in range(steps):
        p *= 1.0 + random.uniform(-0.004, 0.004)
        out.append(p)
    return out


def run(symbol: str, steps: int, fee_bps: float, slippage_bps: float) -> None:
    prices = _synthetic_price_path(steps)
    model = OnlineLogisticRegimeModel()
    returns: list[float] = []
    positions: list[float] = []

    poly = None
    try:
        poly = fetch_polymarket_snapshot()
    except Exception:
        pass

    for i in range(1, len(prices)):
        try:
            mkt = fetch_binance_snapshot(symbol)
            mkt.last_price = prices[i]
        except Exception:
            from .types import MarketSnapshot

            mkt = MarketSnapshot(symbol=symbol, last_price=prices[i], bid_ask_imbalance=0.0, volatility_hint=0.0)

        if poly is None:
            from .types import PolymarketSnapshot

            poly = PolymarketSnapshot(market_slug="synthetic", yes_price=0.51, no_price=0.49, liquidity=2_500_000)

        fv = build_features(mkt, poly, prev_price=prices[i - 1])
        x = [fv.momentum, fv.cross_sentiment_gap, fv.liquidity_pressure, fv.vol_pressure]

        realized = (prices[i] - prices[i - 1]) / prices[i - 1]
        y = 1 if realized > 0 else 0
        p_up = model.update(x, y)
        pos = target_position(p_up, max_abs_position=1.0)

        returns.append(realized)
        positions.append(pos)

    res = run_backtest(returns, positions, fee_bps=fee_bps, slippage_bps=slippage_bps)
    print("=== Crypto MicroAlpha Report ===")
    print(f"symbol: {symbol}")
    print(f"steps: {steps}")
    print(f"total_return: {res.total_return:.4%}")
    print(f"max_drawdown: {res.max_drawdown:.4%}")
    print(f"trades: {res.trades}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Crypto MicroAlpha Lab CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    run_p = sub.add_parser("run", help="Run sample research/backtest loop")
    run_p.add_argument("--symbol", default="BTCUSDT")
    run_p.add_argument("--steps", type=int, default=120)
    run_p.add_argument("--fee-bps", type=float, default=4.0)
    run_p.add_argument("--slippage-bps", type=float, default=2.0)

    args = parser.parse_args()
    if args.command == "run":
        run(args.symbol, args.steps, args.fee_bps, args.slippage_bps)


if __name__ == "__main__":
    main()
