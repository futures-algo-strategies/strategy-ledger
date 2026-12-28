"""Worked example: a published idea, from price file to verdict.

The idea, from a well-known trading primer: stocks do better on the first trading day of the month.
The rule: buy at the last close of each month, sell at the next day's close.

    python first_day_of_month.py daily.csv
    python first_day_of_month.py daily.csv 2016      only the years from 2016 on

daily.csv   date, close       (adjusted for splits and dividends; bring your own, none is included)

Without a file it runs on made-up prices with no edge, so that you can see the output.
Needs numpy and pandas. Licence: MIT.
"""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "checker"))
import check_trades as ct


def load(path=None):
    if path is None:
        rng = np.random.default_rng(1)
        days = pd.bdate_range("2000-01-03", periods=6000)
        return pd.DataFrame({"time": days, "close": 100 * np.exp(np.cumsum(rng.normal(0.0002, 0.011, 6000)))})
    d = pd.read_csv(path)
    d.columns = [c.strip().lower() for c in d.columns]
    return d.rename(columns={"date": "time"})[["time", "close"]]


def first_day_trades(bars):
    b = ct.load_bars(bars)
    month = b.time.dt.to_period("M")
    last = np.flatnonzero((month != month.shift(-1)).to_numpy()[:-1])       # the last trading day of each month
    return pd.DataFrame({"entry_time": b.time.to_numpy()[last], "exit_time": b.time.to_numpy()[last + 1], "side": "long",
                         "entry_price": b.close.to_numpy()[last], "exit_price": b.close.to_numpy()[last + 1]})


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else None
    bars = load(path)
    if len(sys.argv) > 2:
        bars = bars[pd.to_datetime(bars["time"]).dt.year >= int(sys.argv[2])]
    print("Your file\n" if path else "Made-up prices with no edge (give a CSV file to use real ones)\n")
    r, flags = ct.check(first_day_trades(bars), bars, cost=0.02, percent=True)
    print(ct.report(r, flags, " %"))
