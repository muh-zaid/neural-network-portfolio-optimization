"""Download adjusted close prices for the 10-ETF universe from Yahoo Finance.

No market data is committed to this repository. Running this script is
optional: it caches prices to data/prices.csv, which the notebook then
loads. Without the cache, the notebook downloads the same data itself.

Usage: python scripts/download_data.py
"""
from pathlib import Path

import pandas as pd
import yfinance as yf

TICKERS = ["EEM", "EFA", "GLD", "IWM", "LQD", "QQQ", "SPY", "TLT", "VNQ", "XLE"]
START, END = "2015-01-01", "2025-12-31"


def main():
    root = Path(__file__).resolve().parent.parent
    cache = root / "data" / "prices.csv"
    # One ticker at a time: parallel yfinance downloads can be flaky.
    closes = {}
    for ticker in TICKERS:
        d = yf.download(ticker, start=START, end=END, auto_adjust=True,
                        threads=False, progress=False, timeout=30)
        close = d["Close"]
        closes[ticker] = close.iloc[:, 0] if close.ndim > 1 else close
    prices = pd.DataFrame(closes)[TICKERS].dropna()
    cache.parent.mkdir(exist_ok=True)
    prices.to_csv(cache)
    print(f"wrote {cache} shape={prices.shape} "
          f"{prices.index[0].date()} to {prices.index[-1].date()}")


if __name__ == "__main__":
    main()
