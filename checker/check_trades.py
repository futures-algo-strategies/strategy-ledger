"""Check a list of trades for the ways a back-test usually fools its author.

    python check_trades.py trades.csv --cost 1.5
    python check_trades.py trades.csv --cost 1.5 --bars bars.csv --tried 40

trades.csv   entry_time, exit_time, side, entry_price, exit_price      (side: long / short, or 1 / -1)
             Prices can be replaced by one column, pnl: the profit of each trade before costs.
bars.csv     time, close      (optional, needed for the random-entry test; any bar size)

--cost       cost of one round trip (commission, spread and slippage), in the units of the profit
--percent    work in percent of the entry price instead of price points
--multiplier money per point, for example 20 for one NQ contract (ignored with --percent)
--tried      how many versions of the idea you tested before keeping this one. Be honest.
--stamp      "close" if a bar's time is when it finished (default), "open" if it is when it started

What it checks
  1 costs          the result after one and two times your cost
  2 luck           a t-statistic on daily results, compared with the bar your number of tries calls for
  3 periods        each year, and each half of the trades
  4 big days       what is left without the ten best days
  5 random entries the same trades (same side, same holding time, same time of day, same year) on random days
  6 price check    your fill prices against the bars. A large gap is often a look-ahead or a fill nobody would get.

A flag means "look here", not "this rule is bad". No flags does not mean that a rule works: the list you give it
may already be the best of many, or come from a back-test with a bug. The next step is always new data.

Needs numpy and pandas. Licence: MIT.
"""
import argparse
import math
from statistics import NormalDist

import numpy as np
import pandas as pd

SIDES = {"long": 1, "buy": 1, "1": 1, "1.0": 1, "+1": 1, "short": -1, "sell": -1, "-1": -1, "-1.0": -1}


def load_trades(path_or_frame):
    """Read and validate a trade list. Raises ValueError with a plain message when something is wrong."""
    t = path_or_frame.copy() if isinstance(path_or_frame, pd.DataFrame) else pd.read_csv(path_or_frame)
    t.columns = [str(c).strip().lower() for c in t.columns]
    missing = [c for c in ("entry_time", "exit_time", "side") if c not in t]
    if missing:
        raise ValueError(f"missing column(s): {', '.join(missing)}")
    if "pnl" not in t and not {"entry_price", "exit_price"} <= set(t):
        raise ValueError("give either entry_price and exit_price, or pnl")
    for c in ("entry_time", "exit_time"):
        t[c] = _times(t[c], c)
    t["side"] = t["side"].astype(str).str.strip().str.lower().map(SIDES)
    if t["side"].isna().any():
        raise ValueError("side must be long / short or 1 / -1")
    if (t["exit_time"] < t["entry_time"]).any():
        raise ValueError(f"{int((t['exit_time'] < t['entry_time']).sum())} trade(s) end before they start")
    numbers = [c for c in ("entry_price", "exit_price", "pnl") if c in t]
    for c in numbers:
        t[c] = pd.to_numeric(t[c], errors="coerce")
    if t[numbers].isna().any().any():
        raise ValueError("a price or pnl is missing or is not a number")
    if len(t) < 2:
        raise ValueError("at least two trades are needed")
    return t.sort_values("entry_time", kind="stable").reset_index(drop=True)


def load_bars(path_or_frame):
    b = path_or_frame.copy() if isinstance(path_or_frame, pd.DataFrame) else pd.read_csv(path_or_frame)
    b.columns = [str(c).strip().lower() for c in b.columns]
    if not {"time", "close"} <= set(b):
        raise ValueError("bars need the columns time and close")
    b["time"], b["close"] = _times(b["time"], "time"), pd.to_numeric(b["close"], errors="coerce")
    return b.dropna(subset=["close"]).drop_duplicates("time").sort_values("time").reset_index(drop=True)


def _times(column, name):
    out = pd.to_datetime(column, errors="coerce")
    if out.isna().any():
        raise ValueError(f"{name}: {int(out.isna().sum())} value(s) are not a date or time")
    if getattr(out.dt, "tz", None) is not None:
        raise ValueError(f"{name}: remove the time zone, and use the same local time in both files")
    return out


def gross_profit(t, percent=False, multiplier=1.0):
    """Profit of each trade before costs, in percent or in money."""
    if "entry_price" in t and "exit_price" in t:
        move = t["side"] * (t["exit_price"] - t["entry_price"])
        return (100 * move / t["entry_price"] if percent else move * multiplier).to_numpy(float)
    return t["pnl"].to_numpy(float)


def summary(x):
    x = np.asarray(x, float)
    curve = np.concatenate([[0.0], np.cumsum(x)])
    lost = -x[x < 0].sum()
    return {"trades": len(x), "win_rate": float((x > 0).mean()), "mean": float(x.mean()), "total": float(x.sum()),
            "profit_factor": float(x[x > 0].sum() / lost) if lost > 0 else math.inf,
            "max_drawdown": float((np.maximum.accumulate(curve) - curve).max())}


def daily_t(net, days):
    """t-statistic of the mean trade. Trades of one day are treated as one draw, because they move together."""
    net = np.asarray(net, float)
    resid = pd.Series(net - net.mean()).groupby(np.asarray(days)).sum().to_numpy()
    k = len(resid)
    if k < 2 or not np.any(resid):
        return math.nan
    return float(net.mean() / (math.sqrt((resid ** 2).sum() * k / (k - 1)) / len(net)))


def needed_t(tried=1, level=0.05):
    """The t a rule needs so that the best of `tried` useless rules gets there only 5 % of the time."""
    return NormalDist().inv_cdf((1 - level) ** (1 / max(1, int(tried))))


def _locate(times, bar_times, stamp):
    """Index of the first bar whose close is known at or after each time. -1 when there is none."""
    if stamp == "open":      # the bar that starts at t closes when the next one starts
        i = np.searchsorted(bar_times, times, side="left") - 1
    else:
        i = np.searchsorted(bar_times, times, side="left")
    return np.where((i >= 0) & (i < len(bar_times)), i, -1)


def random_entries(t, bars, percent=False, multiplier=1.0, draws=1000, seed=0, stamp="close"):
    """Replace each entry by a random bar at the same time of day in the same year; keep side and holding time.

    Everything is priced at bar closes, the real trades too, so a difference is about WHEN you traded, not about fills.
    Returns the real mean, the mean of every random draw, the bar index of each usable trade, and how many trades had fewer than
    five other bars at their time of day in that year. Those are compared with bars from the whole file instead."""
    when, px = bars["time"].to_numpy(), bars["close"].to_numpy(float)
    i, j = _locate(t["entry_time"].to_numpy(), when, stamp), _locate(t["exit_time"].to_numpy(), when, stamp)
    usable = (i >= 0) & (j >= i)
    hold = np.maximum(j - i, 1)
    usable &= i + hold < len(px)
    if usable.sum() < 2:
        raise ValueError("the bars do not cover the trades (check dates and time zone)")
    side = t["side"].to_numpy(float)

    def value(a, b, s):
        move = s * (px[b] - px[a])
        return 100 * move / px[a] if percent else move * multiplier

    real = value(i[usable], i[usable] + hold[usable], side[usable])
    stamp_ = pd.DatetimeIndex(when)
    minute, year, day = stamp_.hour * 60 + stamp_.minute, stamp_.year.to_numpy(), stamp_.normalize().to_numpy()
    groups = pd.Series(np.arange(len(px))).groupby([year, np.asarray(minute)]).indices
    rng, total, n, loose = np.random.default_rng(seed), np.zeros(draws), 0, 0
    for a, h, s in zip(i[usable], hold[usable], side[usable]):
        pool = groups[(year[a], minute[a])]
        pool = pool[(pool + h < len(px)) & (day[pool] != day[a])]
        if len(pool) < 5:
            pool = np.arange(len(px) - h)
            loose += 1
        pick = rng.choice(pool, draws)
        total += value(pick, pick + h, s)
        n += 1
    return float(real.mean()), total / n, np.where(usable, i, -1), loose


def check(trades, bars=None, cost=0.0, percent=False, multiplier=1.0, tried=1, draws=1000, seed=0, stamp="close"):
    """Run every check. Returns (results, flags); flags is a list of plain sentences."""
    t = load_trades(trades)
    has_prices = "entry_price" in t and "exit_price" in t
    if percent and not has_prices:
        raise ValueError("--percent needs entry_price and exit_price")
    gross = gross_profit(t, percent, multiplier)
    net = gross - cost
    days = t["entry_time"].dt.normalize().to_numpy()
    r, flags = {"gross": summary(gross), "net": summary(net), "double_cost": summary(gross - 2 * cost)}, []

    if t.duplicated(["entry_time", "exit_time", "side"]).any():
        flags.append(f"{int(t.duplicated(['entry_time', 'exit_time', 'side']).sum())} trades are exact repeats of another trade.")
    if cost <= 0:
        flags.append("No cost was given. Most small edges are smaller than the cost of trading them.")
    if r["net"]["mean"] <= 0:
        flags.append("The rule loses money after costs.")
    elif r["double_cost"]["mean"] <= 0:
        flags.append("Twice the assumed cost turns the profit into a loss.")

    r["t"], r["needed_t"], r["days"] = daily_t(net, days), needed_t(tried), len(np.unique(days))
    if not r["t"] >= r["needed_t"]:
        flags.append(f"t is {r['t']:.2f}. With {tried} version(s) tried, luck alone reaches {r['needed_t']:.2f} one time in twenty.")
    if len(net) < 100:
        flags.append(f"Only {len(net)} trades. Small samples swing a lot.")

    half = len(net) // 2
    r["halves"] = [summary(net[:half]), summary(net[half:])]
    r["years"] = {int(y): summary(net[t["entry_time"].dt.year.to_numpy() == y]) for y in sorted(t["entry_time"].dt.year.unique())}
    if r["net"]["mean"] > 0 and min(h["mean"] for h in r["halves"]) <= 0:
        flags.append("One half of the trades makes no money.")
    lost = [y for y, s in r["years"].items() if s["mean"] <= 0]
    if r["net"]["mean"] > 0 and len(lost) * 2 >= len(r["years"]) > 1:
        flags.append(f"{len(lost)} of {len(r['years'])} years make no money.")

    by_day = pd.Series(net).groupby(days).sum().sort_values(ascending=False)
    keep = ~np.isin(days, by_day.index[:10].to_numpy())
    r["without_best_10_days"] = summary(net[keep]) if keep.sum() > 1 else None
    if r["net"]["total"] > 0 and r["without_best_10_days"] and r["without_best_10_days"]["total"] <= 0:
        flags.append("Without the ten best days there is no profit.")

    if bars is not None:
        b = load_bars(bars)
        real, rand, idx, loose = random_entries(t, b, percent, multiplier, draws, seed, stamp)
        r["random"] = {"real_mean": real, "random_mean": float(rand.mean()), "beats": float((rand < real).mean()), "used": int((idx >= 0).sum()), "loose": loose}
        if loose:
            flags.append(f"{loose} trades had fewer than five other bars at the same time of day in their year, so they were compared with bars from any time in the file. That makes the random test weaker.")
        if r["random"]["beats"] < 0.95:
            flags.append(f"Random entries do as well: the real ones beat {r['random']['beats']:.0%} of the random draws (95 % is the usual bar).")
        if r["random"]["used"] < len(t):
            flags.append(f"{len(t) - r['random']['used']} trades lie outside the bars and were left out of the random test.")
        if has_prices:
            r["fill_advantage"] = float(gross[idx >= 0].mean() - real)
            if r["fill_advantage"] > max(cost, 0.25 * abs(r["gross"]["mean"])) and r["gross"]["mean"] > 0:
                flags.append(f"Your prices are {r['fill_advantage']:.2f} a trade better than the bar closes at the same times. Check for look-ahead and for fills nobody would get.")
    return r, flags


def report(r, flags, unit=""):
    line = lambda n, s: f"  {n:<22}{s['trades']:>7,} trades   win {s['win_rate']:>5.1%}   mean {s['mean']:>+9.3f}{unit}   total {s['total']:>+12,.1f}   profit factor {s['profit_factor']:>5.2f}"
    out = ["RESULT", line("before costs", r["gross"]), line("after costs", r["net"]), line("at twice the cost", r["double_cost"]),
           f"  largest drop {r['net']['max_drawdown']:,.1f}{unit} (after costs)", "", "LUCK",
           f"  t {r['t']:.2f} over {r['days']:,} trading days; the bar for your number of tries is {r['needed_t']:.2f}", "", "PERIODS (after costs)",
           line("first half", r["halves"][0]), line("second half", r["halves"][1])] + [line(str(y), s) for y, s in r["years"].items()]
    if r["without_best_10_days"]:
        out += ["", "BIG DAYS", line("without the best 10", r["without_best_10_days"])]
    if "random" in r:
        q = r["random"]
        out += ["", "RANDOM ENTRIES (before costs, all priced at bar closes)",
                f"  yours {q['real_mean']:+.3f}{unit}   random {q['random_mean']:+.3f}{unit}   yours beat {q['beats']:.1%} of the draws"]
    if "fill_advantage" in r:
        out.append(f"  your fills against the bar closes: {r['fill_advantage']:+.3f}{unit} a trade")
    return "\n".join(out + ["", f"FLAGS ({len(flags)})"] + [f"  - {f}" for f in flags or ["None. That is not proof: test the frozen rule on new data."]])


def main(argv=None):
    p = argparse.ArgumentParser(description="Check a trade list for costs, luck, weak periods, big days and random entries.")
    p.add_argument("trades")
    p.add_argument("--bars")
    p.add_argument("--cost", type=float, default=0.0)
    p.add_argument("--percent", action="store_true")
    p.add_argument("--multiplier", type=float, default=1.0)
    p.add_argument("--tried", type=int, default=1)
    p.add_argument("--draws", type=int, default=1000)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--stamp", choices=["close", "open"], default="close")
    a = p.parse_args(argv)
    try:
        r, flags = check(a.trades, a.bars, a.cost, a.percent, a.multiplier, a.tried, a.draws, a.seed, a.stamp)
    except (ValueError, OSError) as e:
        p.exit(2, f"Cannot check this file: {e}\n")
    print(report(r, flags, " %" if a.percent else ""))


if __name__ == "__main__":
    main()
