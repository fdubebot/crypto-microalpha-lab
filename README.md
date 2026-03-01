# Crypto MicroAlpha Lab

A Python toolkit for researching short-horizon crypto signals by combining:
- **Polymarket** market-implied sentiment
- **Crypto exchange** (Binance spot) microstructure
- Lightweight **AI regime classification**

## Highlights
- Modular architecture (`data`, `features`, `ai`, `strategy`, `backtest`)
- Pure-Python online logistic classifier (no heavy ML dependency)
- Deterministic backtest with configurable fee/slippage
- CLI workflow for quick experimentation

## Quickstart
```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
crypto-microalpha run --symbol BTCUSDT --steps 50
```

## CLI
```bash
crypto-microalpha run --symbol BTCUSDT --steps 100 --fee-bps 4 --slippage-bps 2
```

## Repository structure
- `src/crypto_microalpha/data`: API clients
- `src/crypto_microalpha/features`: signal construction
- `src/crypto_microalpha/ai`: online model
- `src/crypto_microalpha/strategy`: decision logic
- `src/crypto_microalpha/backtest`: simulation engine
- `tests`: unit tests

## Notes
- External APIs may rate-limit; the CLI gracefully falls back to synthetic series if live calls fail.
- This is for research/education, not financial advice.
