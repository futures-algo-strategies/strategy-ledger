"""Bug demo 3: a stop that always fills at the stop price.

Daily bars, long only, a stop 1 % below the entry. When the next day OPENS below the stop, no one
could have sold at the stop price: the first price available is the open.

BUGGY  every stop fills exactly at the stop price.
FIXED  the fill is the first price that traded at or below the stop. After a gap, that is the open.

The price series is a pure random walk with overnight gaps, so the true edge is zero. The buggy
version still shows a steady profit, because it quietly erases the worst part of its bad nights.

Synthetic data only. Needs numpy.  Licence: MIT.
"""
import numpy as np

DAYS, STOP, HOLD, STEPS = 60_000, 0.01, 5, 78
GAP, DAY = 0.007, 0.009                                         # size of the overnight gap and of the day session
rng = np.random.default_rng(11)

# each day: a gap from the last close to the open, then a day session of 78 small steps.
# The small terms subtracted here make the expected percent change exactly zero.
gap = rng.normal(-GAP ** 2 / 2, GAP, DAYS)
path = np.cumsum(rng.normal(-DAY ** 2 / 2 / STEPS, DAY / np.sqrt(STEPS), (DAYS, STEPS)), axis=1)
last_close = np.concatenate([[0.0], np.cumsum(gap + path[:, -1])[:-1]])
prices = np.exp(np.column_stack([last_close + gap, (last_close + gap)[:, None] + path]))      # the open, then every step
close = prices[:, -1]


def run(honest):
    """Buy every fifth close, hold up to five days."""
    out = []
    for d in range(0, DAYS - HOLD - 1, HOLD):
        entry = close[d]
        stop, after = entry * (1 - STOP), prices[d + 1:d + HOLD + 1].ravel()
        hit = np.flatnonzero(after <= stop)
        exit_ = after[-1] if not len(hit) else after[hit[0]] if honest else stop
        out.append(100 * (exit_ / entry - 1))
    return np.array(out)


def report(label, x):
    print(f"{label:<6} trades {len(x):6,d} | win rate {(x > 0).mean():5.1%} | mean {x.mean():+.3f} % a trade | "
          f"worst {x.min():+6.2f} % | t-statistic {x.mean() / (x.std(ddof=1) / np.sqrt(len(x))):+5.1f}")


if __name__ == "__main__":
    print("Random walk with overnight gaps, buy the close, 1 % stop, hold five days\n")
    report("BUGGY", run(False))
    report("FIXED", run(True))
    print("\nThe worst buggy trade is exactly the stop. Real overnight losses do not stop there.")
