"""Bug demo 4: a limit order that fills whenever its price prints.

You rest a buy order at the bid. The tape prints your price. Were you filled? Only if everyone who
was in line before you was filled first. A cautious test counts a fill only when the price trades
THROUGH the order, because then the whole line must have been filled.

BUGGY   filled as soon as a trade prints at the order's price.
FIXED   filled only when a trade prints one tick below it (last in line).

The mid price is a pure random walk, and trades print at the bid or at the ask. The buggy version
collects half the spread on every entry. The fixed one is filled mostly when the market is falling
through its order, which is what resting orders feel like in real life. The truth lies between the
two and depends on your place in line, so a rule that works only in the buggy version is not a rule.

Synthetic data only. Needs numpy.  Licence: MIT.
"""
import numpy as np

STEPS, WAIT, HOLD = 2_000_000, 30, 60
rng = np.random.default_rng(5)
mid = np.cumsum(rng.choice([-1, 0, 1], STEPS, p=[0.1, 0.8, 0.1])).astype(float)      # in ticks
prints = mid + rng.choice([-0.5, 0.5], STEPS)                                        # a sale at the bid or a purchase at the ask


def run(must_trade_through):
    """Every 100 steps rest a buy order at the bid for 30 steps; if filled, sell at the mid price 60 steps later."""
    out, sent = [], 0
    for s in range(0, STEPS - WAIT - HOLD - 2, 100):
        order = mid[s] - 0.5
        sent += 1
        level = order - 1 if must_trade_through else order
        hit = np.flatnonzero(prints[s + 1:s + 1 + WAIT] <= level)
        if len(hit):
            f = s + 1 + hit[0]
            out.append(mid[f + HOLD] - order)
    return np.array(out), sent


def report(label, x, sent):
    print(f"{label:<6} filled {len(x) / sent:5.1%} of {sent:,} orders | mean {x.mean():+.3f} ticks a trade | "
          f"t-statistic {x.mean() / (x.std(ddof=1) / np.sqrt(len(x))):+5.1f}")


if __name__ == "__main__":
    print("Random walk, resting buy order at the bid, out at the mid price\n")
    report("BUGGY", *run(False))
    report("FIXED", *run(True))
    print("\nSame orders, same market. The profit was an assumption about who gets filled.")
