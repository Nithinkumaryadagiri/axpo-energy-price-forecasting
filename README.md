# Energy Markets Price Forecasting and Fundamental Analysis

**Synthetic-data learning project.** Built to learn JD skills; not production/commercial experience. Learn, run and explain before interview claims.

Synthetic electricity price series with demand, wind/solar generation, gas price and temperature drivers; residual-load feature, rolling-origin backtest, naive vs regression-style forecast, MAE/RMSE and price-spike flagging. Stdlib only.

## Run
```bash
python3 main.py
python3 -m unittest -v
```

## Learning notes
- Explain data flow, assumptions, limitations and metric definitions.
- Synthetic data only, no real customer/company data.
- Next steps: replace stdlib mocks with the real stack, add visualisation, document metrics.

## Architecture and production structure
See [ARCHITECTURE.md](ARCHITECTURE.md) for the Mermaid pipeline diagram, layer table, failure handling and monitoring design.

| Component | Detail |
|---|---|
| Pipeline | market drivers -> residual load feature -> rolling backtest -> forecast vs naive -> spike monitor |
| Metrics | MAE, RMSE, naive MAE, spike days |
| Tests | unit tests for cleaning, calculations and quality gates |
| Monitoring | quality gates, drift/spike checks, documented alert thresholds |
| Config | `config.json`, `Makefile` run/test targets |
