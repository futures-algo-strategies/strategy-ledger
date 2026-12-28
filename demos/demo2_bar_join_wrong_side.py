"""Bug demo 2: joining a higher-timeframe bar on the wrong side.

Bars here are stamped with their CLOSE time, as many futures data feeds stamp them: the
5-minute bar stamped 10:05 covers 10:00 -> 10:05 and is finished at 10:05.

A 1-minute strategy wants "the state of the 5-minute chart" on every 1-minute bar. The
two frames are joined on the time stamp. There are two ways to line them up:

BUGGY  take the 5-minute bar whose stamp is at or AFTER the 1-minute bar's stamp.
       At 10:02 that is the bar stamped 10:05, which is still forming: its close is
       three minutes in the future.
FIXED  take the last 5-minute bar whose stamp is at or BEFORE the 1-minute bar's stamp.
       At 10:02 that is the bar stamped 10:00, which is complete.

Rule tested (the same in both versions):
    at each 1-minute close, hold for the next minute in the direction of the joined
    5-minute bar (long if it closed above its open, short if below).

The price series is a pure random walk, so the true edge is zero. With the wrong-side
join the rule looks profitable on almost every bar, because the "5-minute direction"
already contains the minute being traded. In pandas the whole difference is one argument:
merge_asof(..., direction="forward") against direction="backward".

Synthetic data only. Needs numpy and pandas.  Licence: MIT.
"""
import numpy as np
import pandas as pd

N_MIN = 500_000                                    # about a year of 24-hour 1-minute bars

rng = np.random.default_rng(11)
close = 20000 + np.cumsum(rng.normal(0.0, 1.0, N_MIN))

m1 = pd.DataFrame({"t": np.arange(1, N_MIN + 1), "close": close})      # t = close stamp, in minutes
m1["next_move"] = m1.close.shift(-1) - m1.close                          # what the next minute pays

# 5-minute bars, close-stamped: the bar stamped 5 covers minutes 1..5
grp = (m1.t - 1) // 5
m5 = pd.DataFrame({
    "t": m1.groupby(grp).t.last().values,
    "open": np.r_[20000.0, close[4:-1:5]][: grp.nunique()],             # previous bar's close
    "close5": m1.groupby(grp).close.last().values,
})
m5 = m5[m5.t % 5 == 0]                                                    # complete bars only
m5["direction"] = np.sign(m5.close5 - m5.open)


def run(direction: str) -> pd.Series:
    """Per-trade profit in points when the 5-minute frame is joined with the given side."""
    j = pd.merge_asof(m1, m5[["t", "direction"]], on="t", direction=direction)
    return (j.direction * j.next_move).dropna()


def report(label: str, pnl: pd.Series) -> None:
    t = pnl.mean() / (pnl.std(ddof=1) / np.sqrt(len(pnl)))
    print(f"{label:<6} trades {len(pnl):7d} | win rate {(pnl > 0).mean():5.1%} | "
          f"mean {pnl.mean():+6.3f} points a trade | t-statistic {t:+7.1f}")


if __name__ == "__main__":
    print("Random walk, close-stamped bars, rule: trade the next minute with the 5-minute bar's direction\n")
    report("BUGGY", run("forward"))       # the bar that is still forming
    report("FIXED", run("backward"))      # the last completed bar
    print("\nThe data has no edge. The buggy profit comes from a 5-minute bar that had not closed yet.")
