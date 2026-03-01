import io
import unittest
from contextlib import redirect_stdout

from crypto_microalpha.ai.regime import OnlineLogisticRegimeModel
from crypto_microalpha.backtest.engine import run_backtest
from crypto_microalpha.cli import run
from crypto_microalpha.features.fusion import build_features
from crypto_microalpha.types import MarketSnapshot, PolymarketSnapshot


class TestFeatures(unittest.TestCase):
    def test_build_features_basic(self):
        m = MarketSnapshot(symbol="BTCUSDT", last_price=101.0, bid_ask_imbalance=0.2, volatility_hint=0.01)
        p = PolymarketSnapshot(market_slug="btc-up", yes_price=0.6, no_price=0.4, liquidity=2_000_000)
        fv = build_features(m, p, prev_price=100.0)
        self.assertGreater(fv.momentum, 0)
        self.assertAlmostEqual(fv.cross_sentiment_gap, 0.0, places=8)
        self.assertGreater(fv.liquidity_pressure, 0)


class TestModel(unittest.TestCase):
    def test_online_model_learns_directionally(self):
        model = OnlineLogisticRegimeModel(learning_rate=0.3)
        for _ in range(80):
            model.update([1.0, 0.2, 0.1, 0.0], 1)
            model.update([-1.0, -0.2, 0.0, 0.1], 0)
        self.assertGreater(model.predict_proba([1.0, 0.2, 0.1, 0.0]), 0.7)
        self.assertLess(model.predict_proba([-1.0, -0.2, 0.0, 0.1]), 0.3)


class TestBacktest(unittest.TestCase):
    def test_backtest_shapes_and_trade_count(self):
        returns = [0.01, -0.005, 0.02]
        positions = [0.5, -0.5, 1.0]
        result = run_backtest(returns, positions, fee_bps=0.0, slippage_bps=0.0)
        self.assertEqual(result.trades, 3)
        self.assertIsInstance(result.total_return, float)
        self.assertGreaterEqual(result.max_drawdown, 0)


class TestCli(unittest.TestCase):
    def test_cli_run_smoke(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            run(symbol="BTCUSDT", steps=20, fee_bps=1.0, slippage_bps=1.0)
        out = buf.getvalue()
        self.assertIn("Crypto MicroAlpha Report", out)


if __name__ == "__main__":
    unittest.main()
