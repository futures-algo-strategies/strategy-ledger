"""Bug demo 1: a session-open look-ahead that turns a random walk into a "strategy".

The setup is common in intraday research: a 24-hour futures market, 1-minute bars, and a
daily table that holds each day's regular-session open (09:30). The daily table is merged
onto the minute bars by calendar date, so EVERY bar of the day carries that day's 09:30
open, including the bars before 09:30, when that price did not exist yet.

Rule tested (the same in both versions):
    at 08:00, if price is below the reference open, buy; if above, sell short;
    close the trade at 16:00.

BUGGY  reference open = today's 09:30 open (merged by date, known only 90 minutes later).
FIXED  reference open = the most recent 09:30 open that has already happened (yesterday's).

The price series is a pure random walk, so the true edge of any rule is zero. The buggy
version still shows a large, very "significant" profit, because knowing that the 09:30
open is above the 08:00 price is knowing the sign of the 08:00 -> 09:30 move.

Synthetic data only. Needs numpy and pandas.  Licence: MIT.
"""
import numpy as np
import pandas as pd

DAYS, MIN_PER_DAY = 1500, 1440          # 24-hour sessions of 1-minute bars
T_DECIDE, T_OPEN, T_EXIT = 8 * 60, 9 * 60 + 30, 16 * 60

rng = np.random.default_rng(7)
steps = rng.normal(0.0, 1.0, DAYS * MIN_PER_DAY)          # one "point" of noise a minute
price = 20000 + np.cumsum(steps)

bars = pd.DataFrame({
    "day": np.repeat(np.arange(DAYS), MIN_PER_DAY),
    "minute": np.tile(np.arange(MIN_PER_DAY), DAYS),        # bar close time, minutes after midnight
    "close": price,
})

# the daily table: one regular-session open per day
daily = bars.loc[bars.minute == T_OPEN, ["day", "close"]].rename(columns={"close": "rth_open"})

# THE BUG: merge by date. Every bar of the day now "knows" the 09:30 open.
buggy = bars.merge(daily, on="day", how="left")

# THE FIX: a bar may only use an open that has already printed.
daily_known = daily.assign(rth_open=daily.rth_open.shift(1))     # at 08:00 only yesterday's open exists
fixed = bars.merge(daily_known, on="day", how="left")


def run(frame: pd.DataFrame) -> pd.Series:
    """Per-day profit in points of the 08:00 rule, exit at 16:00."""
    entry = frame[frame.minute == T_DECIDE].set_index("day")
    exit_ = frame[frame.minute == T_EXIT].set_index("day").close
    side = np.sign(entry.rth_open - entry.close)                  # below the open -> long
    return (side * (exit_ - entry.close)).dropna()


def report(label: str, pnl: pd.Series) -> None:
    t = pnl.mean() / (pnl.std(ddof=1) / np.sqrt(len(pnl)))
    print(f"{label:<6} trades {len(pnl):5d} | win rate {(pnl > 0).mean():5.1%} | "
          f"mean {pnl.mean():+6.2f} points a trade | t-statistic {t:+6.1f}")


if __name__ == "__main__":
    print("Random walk, 1-minute bars, rule: at 08:00 trade toward the session open, exit 16:00\n")
    report("BUGGY", run(buggy))
    report("FIXED", run(fixed))
    print("\nThe data has no edge. The buggy profit is the 08:00 -> 09:30 move, read from the future.")
