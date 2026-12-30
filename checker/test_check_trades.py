"""Tests for check_trades.py. Run: python test_check_trades.py   (or: pytest)"""
import math

import numpy as np
import pandas as pd

import check_trades as ct
from make_sample import make


def small(**change):
    t = pd.DataFrame({"entry_time": ["2024-01-02 10:00", "2024-01-03 10:00", "2024-01-04 10:00"], "exit_time": ["2024-01-02 11:00", "2024-01-03 11:00", "2024-01-04 11:00"],
                      "side": ["long", "short", "long"], "entry_price": [100.0, 100.0, 100.0], "exit_price": [103.0, 101.0, 102.0]})
    return t.assign(**change)


def fails(frame, words):
    try:
        ct.load_trades(frame)
    except ValueError as e:
        assert words in str(e), str(e)
    else:
        raise AssertionError(f"no error for: {words}")


def test_arithmetic_by_hand():
    r, _ = ct.check(small(), cost=0.5)
    assert r["gross"]["total"] == 4.0 and r["net"]["total"] == 2.5          # +3 -1 +2, less three costs
    assert math.isclose(r["net"]["profit_factor"], 4.0 / 1.5) and r["net"]["max_drawdown"] == 1.5
    r, _ = ct.check(small(), multiplier=20)
    assert r["gross"]["total"] == 80.0


def test_t_matches_the_textbook_when_each_day_has_one_trade():
    x = np.random.default_rng(1).normal(0.1, 1, 500)
    assert math.isclose(ct.daily_t(x, np.arange(500)), x.mean() / (x.std(ddof=1) / math.sqrt(500)), rel_tol=1e-9)


def test_repeated_trades_do_not_raise_t():
    x = np.random.default_rng(1).normal(0.1, 1, 500)
    assert math.isclose(ct.daily_t(np.repeat(x, 5), np.repeat(np.arange(500), 5)), ct.daily_t(x, np.arange(500)), rel_tol=1e-9)


def test_more_tries_need_a_higher_t():
    assert math.isclose(ct.needed_t(1), 1.645, abs_tol=0.001) and ct.needed_t(1) < ct.needed_t(20) < ct.needed_t(1000)
    best = np.random.default_rng(2).normal(size=(4000, 50)).max(1)          # 50 useless rules, many times
    assert abs((best > ct.needed_t(50)).mean() - 0.05) < 0.015


def test_bad_files_are_refused():
    fails(small().drop(columns="side"), "missing column")
    fails(small(side=["long", "up", "long"]), "side must be")
    fails(small(exit_time="2023-01-01"), "end before they start")
    fails(small(entry_time="yesterday-ish"), "not a date")
    fails(small(exit_price=[1, None, 2]), "missing or is not a number")
    fails(small().drop(columns=["entry_price"]), "either entry_price")


def test_no_edge_is_flagged_and_planted_edge_is_found():
    bars, none, edge = make()
    r, flags = ct.check(edge, bars, cost=1.0, draws=500)
    assert r["random"]["beats"] > 0.99 and not flags, flags
    r, flags = ct.check(none, bars, cost=1.0, draws=500)
    assert r["random"]["beats"] < 0.95 and any("Random entries" in f for f in flags)


def test_random_entries_are_fair():
    """Useless rules should land evenly between 0 % and 100 %."""
    got = []
    for s in range(60):
        rng = np.random.default_rng(100 + s)
        time = pd.date_range("2021-01-01", periods=600, freq="D")
        px = 1000 + np.cumsum(rng.normal(0, 5, 600))
        a = np.sort(rng.choice(590, 80, replace=False))
        t = pd.DataFrame({"entry_time": time[a], "exit_time": time[a + 3], "side": rng.choice([1, -1], 80), "entry_price": px[a], "exit_price": px[a + 3]})
        got.append(ct.check(t, pd.DataFrame({"time": time, "close": px}), draws=200)[0]["random"]["beats"])
    assert 0.38 < np.mean(got) < 0.62 and np.mean(np.array(got) > 0.95) < 0.15, (np.mean(got), np.mean(np.array(got) > 0.95))


def test_drift_is_not_mistaken_for_skill():
    """Buying at random in a rising market makes money, and random entries make the same."""
    rng = np.random.default_rng(5)
    time = pd.date_range("2021-01-01", periods=1500, freq="D")
    px = 1000 + np.cumsum(rng.normal(2, 5, 1500))
    a = np.sort(rng.choice(1490, 300, replace=False))
    t = pd.DataFrame({"entry_time": time[a], "exit_time": time[a + 5], "side": 1, "entry_price": px[a], "exit_price": px[a + 5]})
    r, flags = ct.check(t, pd.DataFrame({"time": time, "close": px}), cost=0.5, draws=500)
    assert r["t"] > 5 and r["random"]["beats"] < 0.95, (r["t"], r["random"])


def test_impossible_fills_are_flagged():
    bars, none, _ = make()
    cheat = none.assign(entry_price=none.entry_price - 6)                   # bought six points below the market
    r, flags = ct.check(cheat, bars, cost=1.0, draws=200)
    assert abs(r["fill_advantage"] - 6) < 0.01 and any("better than the bar closes" in f for f in flags)


def test_too_few_matching_bars_are_flagged():
    bars, none, _ = make()
    r, flags = ct.check(none, bars, cost=1.0, draws=50)
    assert r["random"]["loose"] == 0 and not any("fewer than five" in f for f in flags)
    time = pd.date_range("2024-01-01", periods=300, freq="7min")            # 35 hours: no time of day comes round five times
    px = 100 + np.cumsum(np.random.default_rng(3).normal(0, 1, 300))
    a = np.arange(5, 285, 14)
    t = pd.DataFrame({"entry_time": time[a], "exit_time": time[a + 3], "side": 1, "entry_price": px[a], "exit_price": px[a + 3]})
    r, flags = ct.check(t, pd.DataFrame({"time": time, "close": px}), cost=0.1, draws=50)
    assert r["random"]["loose"] == len(t) and any("fewer than five" in f for f in flags)


def test_ten_lucky_days_are_flagged():
    rng = np.random.default_rng(8)
    d = pd.bdate_range("2022-01-03", periods=400)
    x = rng.normal(-0.2, 1, 400)
    x[::40] += 30
    _, flags = ct.check(pd.DataFrame({"entry_time": d, "exit_time": d, "side": 1, "pnl": x}), cost=0.01)
    assert any("ten best days" in f for f in flags)


def test_open_stamped_bars():
    """A 10:00 fill is the close of the bar stamped 10:00 (close-stamped) or 09:59 (open-stamped)."""
    start = pd.date_range("2024-01-02 09:30", periods=60, freq="min")
    when = np.array([np.datetime64("2024-01-02 10:00")])
    assert ct._locate(when, (start + pd.Timedelta("1min")).to_numpy(), "close")[0] == ct._locate(when, start.to_numpy(), "open")[0] == 29


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for f in tests:
        f()
        print("ok  ", f.__name__)
    print(f"{len(tests)} tests passed")
