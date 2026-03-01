from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence


@dataclass
class BacktestResult:
    total_return: float
    trades: int
    max_drawdown: float


def run_backtest(returns: Sequence[float], positions: Sequence[float], fee_bps: float = 4.0, slippage_bps: float = 2.0) -> BacktestResult:
    if len(returns) != len(positions):
        raise ValueError("returns and positions length mismatch")

    equity = 1.0
    peak = 1.0
    max_dd = 0.0
    prev_pos = 0.0
    trades = 0
    friction = (fee_bps + slippage_bps) / 10_000.0

    for r, pos in zip(returns, positions):
        turn = abs(pos - prev_pos)
        if turn > 0:
            trades += 1
        pnl = pos * r - turn * friction
        equity *= (1.0 + pnl)
        peak = max(peak, equity)
        dd = (peak - equity) / peak if peak > 0 else 0.0
        max_dd = max(max_dd, dd)
        prev_pos = pos

    return BacktestResult(total_return=equity - 1.0, trades=trades, max_drawdown=max_dd)
