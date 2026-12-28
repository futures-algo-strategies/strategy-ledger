"""Bug demo 5: profit from a price jump that nobody could trade.

A futures contract expires every quarter, and the next one usually trades at a different price. Glue
the contracts together and the chart jumps on every roll day. No one earned that jump: you sold the
old contract at its price and bought the new one at its own.

BUGGY   the contracts are simply placed one after the other.
FIXED   the profit of each day is measured inside one contract.

Each contract is a pure random walk, and the next contract is always 60 points higher. The true edge
is zero. The buggy version pays any rule that likes to be long, and a trend rule most of all.

Synthetic data only. Needs numpy.  Licence: MIT.
"""
import numpy as np

QUARTERS, DAYS, STEP_UP = 4000, 63, 60.0
rng = np.random.default_rng(2)
change = rng.normal(0, 40, QUARTERS * DAYS)                     # true daily change inside the contract being held
roll = np.zeros(QUARTERS * DAYS)
roll[DAYS::DAYS] = STEP_UP                                      # the new contract is quoted higher
glued = 20_000 + np.cumsum(change + roll)
adjusted = 20_000 + np.cumsum(change)                           # the same history with the jumps taken out


def trend_rule(price):
    """Long for the next day when the close is above its 20-day average, else flat. Returns points a day held."""
    mean = np.convolve(price, np.ones(20) / 20, "valid")
    long_ = price[19:-1] > mean[:-1]
    return np.diff(price)[19:][long_]


def report(label, x):
    print(f"{label:<6} days held {len(x):6,d} | mean {x.mean():+.2f} points a day | t-statistic {x.mean() / (x.std(ddof=1) / np.sqrt(len(x))):+5.1f}")


if __name__ == "__main__":
    print("Random-walk futures, 60 points between contracts, long above the 20-day average\n")
    report("BUGGY", trend_rule(glued))
    report("FIXED", trend_rule(adjusted))
    print("\nThe same thing happens to a stock chart that is not adjusted for splits and dividends.")
