"""Write three sample files: made-up bars and two made-up trade lists, one with no edge and one with a planted edge.

    python make_sample.py          then, for example:
    python check_trades.py sample_no_edge.csv --bars sample_bars.csv --cost 1

Synthetic data only. Licence: MIT.
"""
import numpy as np
import pandas as pd


def make(days=1000, seed=3):
    """Five-minute bars, 09:35 to 16:00, a pure random walk, plus 40 minutes of drift after a hidden signal on some days."""
    rng = np.random.default_rng(seed)
    dates, per_day = pd.bdate_range("2020-01-01", periods=days), 78
    step = rng.normal(0, 4.0, (days, per_day))
    signal = rng.random(days) < 0.4
    step[signal, 13:21] += 1.5                                   # the planted edge: 10:40 to 11:15
    price = 10000 + np.cumsum(step.ravel())
    offsets = pd.to_timedelta(575 + 5 * np.arange(per_day), unit="min")
    time = np.concatenate([(d + offsets).to_numpy() for d in dates])
    bars = pd.DataFrame({"time": time, "close": price.round(2)})

    def trades(chosen):
        a = np.flatnonzero(chosen) * per_day + 12
        b = a + 8
        return pd.DataFrame({"entry_time": time[a], "exit_time": time[b], "side": "long", "entry_price": bars.close.to_numpy()[a], "exit_price": bars.close.to_numpy()[b]})

    return bars, trades(rng.permutation(signal)), trades(signal)


if __name__ == "__main__":
    b, no_edge, edge = make()
    b.to_csv("sample_bars.csv", index=False)
    no_edge.to_csv("sample_no_edge.csv", index=False)
    edge.to_csv("sample_planted_edge.csv", index=False)
    print("wrote sample_bars.csv, sample_no_edge.csv, sample_planted_edge.csv")
