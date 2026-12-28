"""Bug demo 6: keeping the best of many tries.

Nothing is coded wrong here. The mistake is in what gets reported.

BUGGY   test 500 useless rules, keep the best one, and show its result on the data that chose it.
FIXED   show the same rule on days it has never seen.

Each "rule" buys or sells at random every day in a market with no edge. The best of 500 still looks
like a discovery. The checker in this repository has a --tried option for this reason.

Synthetic data only. Needs numpy.  Licence: MIT.
"""
import numpy as np

RULES, DAYS, REPEATS = 500, 1000, 40
rng = np.random.default_rng(9)


def t_stat(x):
    return x.mean(axis=-1) / (x.std(axis=-1, ddof=1) / np.sqrt(x.shape[-1]))


def one_search():
    market = rng.normal(0, 1, 2 * DAYS)
    results = rng.choice([-1, 1], (RULES, 2 * DAYS)) * market
    seen, unseen = results[:, :DAYS], results[:, DAYS:]
    best = t_stat(seen).argmax()
    return t_stat(seen[best]), t_stat(unseen[best])


if __name__ == "__main__":
    pairs = np.array([one_search() for _ in range(REPEATS)])
    print(f"The best of {RULES} random rules, the search repeated {REPEATS} times\n")
    print(f"BUGGY  t-statistic on the days that chose it: average {pairs[:, 0].mean():+.2f}, lowest {pairs[:, 0].min():+.2f}")
    print(f"FIXED  t-statistic on days it never saw:      average {pairs[:, 1].mean():+.2f}")
    print("\nA t of 2 means something for one rule written down first. For the best of 500 it means nothing.")
