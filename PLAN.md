# PLAN

## Project: Crypto MicroAlpha Lab

Build a research + execution-oriented Python toolkit that fuses **Polymarket sentiment microstructure** with **crypto spot market data** to generate and evaluate short-horizon alpha signals.

## Why this is valuable
- Bridges prediction-market positioning (Polymarket) with liquid crypto execution venues.
- Provides an extensible baseline for systematic signal research.
- Produces a practical CLI workflow: collect -> feature engineer -> infer regime -> simulate strategy.

## Scope for this iteration
1. Data connectors
   - Polymarket event/market snapshot client (HTTP + robust parsing).
   - Binance spot ticker/depth client.
2. Feature engineering
   - Cross-market imbalance, sentiment spread, and volatility-pressure signals.
3. AI component
   - Online logistic model (pure Python) for regime classification.
4. Strategy layer
   - Position sizing from model confidence + risk caps.
5. Backtest engine
   - Event-loop simulation with fees/slippage.
6. CLI and docs
   - Single command workflow to run sample research and print metrics.
7. Tests
   - Unit tests for parsing, feature pipeline, model, and backtest behavior.

## Follow-up roadmap
- Streaming websocket ingestion.
- Portfolio-level multi-market optimizer.
- Exchange execution adapters + paper trading daemon.
- Optional FPGA/verilator acceleration for feature extraction path.
