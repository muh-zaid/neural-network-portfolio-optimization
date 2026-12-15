# End-to-End Neural Network for Portfolio Optimization

MLP and LSTM models learn long-only portfolio weights directly from ETF
market features, trained on a portfolio-level loss, and are benchmarked
against static mean-variance optimization (MVO) on a held-out test period.

## Overview

Instead of the traditional two-step approach (forecast returns, then
optimize weights), the networks output portfolio weights directly through a
softmax layer, so weights are long-only and fully invested by construction.
Training minimizes a custom loss combining negative Sharpe ratio, a
turnover penalty, and a drawdown penalty, so the models are optimized on
portfolio-level outcomes rather than prediction error.

## Data

- Universe: 10 ETFs (EEM, EFA, GLD, IWM, LQD, QQQ, SPY, TLT, VNQ, XLE),
  spanning US large/small/tech equity, developed and emerging international
  equity, corporate and long Treasury bonds, gold, real estate, and energy.
- Source: Yahoo Finance adjusted close prices via `yfinance`
  (`auto_adjust=True`), 2015-01-01 to 2025-12-31. No market data is
  committed to this repository; the notebook downloads it on run, or run
  `python scripts/download_data.py` first to cache it under `data/`.
- Sample: 2,765 trading days (2015-01-02 to 2025-12-30). After feature
  engineering, 2,702 rows from 2015-04-06.
- Features: 110 engineered features (11 per ETF: daily return, lagged
  returns, rolling volatility, moving-average ratios, momentum). The MLP
  uses all 110; the LSTM uses a 60-feature subset (returns, lags, momentum).

## Method

- Chronological 70/15/15 split: train 2015-04-06 to 2022-10-05,
  validation 2022-10-06 to 2024-05-16, test 2024-05-17 to 2025-12-30.
  Features are standardized with a scaler fit on the training period only.
- Benchmark: MVO estimated on the training period (SLSQP, maximum Sharpe,
  long-only, 20% per-asset cap), then held static over the test period.
- Models: MLP on flattened 21-day windows (21 x 110 inputs) and LSTM on
  21-day sequences (21 x 60), each ending in a softmax weight layer.
  Five hyperparameter configurations per family; the configuration with the
  best validation loss is selected (MLP Experiment 4, LSTM Experiment 3).
- Backtest: daily rebalancing on the test period, gross of transaction
  costs. Sharpe ratios use a risk-free rate of zero; annual return is
  arithmetic (mean daily return x 252).

## Results

Test period 2024-05-17 to 2025-12-30 (406 trading days):

| Metric | MVO | MLP (Exp 4) | LSTM (Exp 3) |
|---|---:|---:|---:|
| Cumulative return | 31.86% | 87.76% | 44.18% |
| Annual return (arithmetic) | 17.72% | 40.99% | 23.67% |
| Annual volatility | 10.52% | 19.46% | 13.79% |
| Sharpe ratio (rf = 0) | 1.6842 | 2.1061 | 1.7167 |
| Max drawdown | -9.17% | -10.16% | -14.69% |
| Mean daily turnover | 0 (static) | 1.0710 | 0.7992 |

Best validation losses were -1.7935 (MLP Exp 4) and -1.3259 (LSTM Exp 3).
On average over the test period the MLP concentrated in QQQ (41.89%),
TLT (21.97%), and XLE (21.56%), while the LSTM was more diversified
(GLD 28.01%, LQD 17.13%, IWM 16.94%). The MVO benchmark held GLD, QQQ,
SPY, and TLT at the 20% cap, with LQD at 15.51% and XLE at 4.49%.

## Repository structure

```
README.md
requirements.txt
scripts/download_data.py   # optional: cache Yahoo Finance prices to data/
notebooks/neural-network-portfolio-optimization.ipynb
```

## How to run

```bash
pip install -r requirements.txt
python scripts/download_data.py   # optional; the notebook can download directly
jupyter notebook notebooks/neural-network-portfolio-optimization.ipynb
```

Run the notebook top to bottom. A CPU is sufficient. The notebook ships
with its stored outputs, including all figures.

## References

- Markowitz, H. (1952). Portfolio Selection. *Journal of Finance*.
- Sharpe, W. F. (1966). Mutual Fund Performance. *Journal of Business*.
- Hochreiter, S., & Schmidhuber, J. (1997). Long Short-Term Memory.
  *Neural Computation*.
- Gu, S., Kelly, B., & Xiu, D. (2020). Empirical Asset Pricing via Machine
  Learning. *Review of Financial Studies*.
- Heaton, J. B., Polson, N. G., & Witte, J. H. (2017). Deep Learning for
  Finance: Deep Portfolios. *Applied Stochastic Models in Business and
  Industry*.
- Zhang, Z., Zohren, S., & Roberts, S. (2020). Deep Learning for Portfolio
  Optimization. *Journal of Financial Data Science*.
