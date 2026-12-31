# ZenTrend: the trend indicator used in some tests

ZenTrend is a trend indicator I wrote. It is open source, and you can read the code or put it on a chart here: [ZenTrend Price Cycles on TradingView](https://www.tradingview.com/script/ejF1HAxX-ZenTrend-Price-Cycles/). I published it in December 2023.

It answers two questions. Which way is price drifting, and is that drift speeding up or slowing down? It uses closing prices only, so it holds no information that is not already on the chart.

![The fast and slow ZenTrend lines under price](charts/zentrend.svg)

## How it is calculated

1. Fit a straight line (a linear regression) to the last 20 closes and note where the line ends. Do the same for the last 25 closes.
2. Compare each line end with where it was 10 bars earlier, and divide by 10. That is the average move per bar. The 20-bar version is the fast line and the 25-bar version is the slow line.
3. Plot both around zero. Above zero, price has been drifting up. Below zero, it has been drifting down.

## How the tests read it

- Side: the fast line above the slow line counts as up, and below it as down. The cross is where that changes.
- Turn: the fast line itself starts to rise or fall, even before it crosses. Some entries call this a curl.
- Sign: the fast line is above or below zero.

## Settings

The TradingView page describes channels of 35 and 100 bars. The tests in this ledger used 20 and 25, which react much faster, so the script will not match these tests at 35 and 100. The steps above and the code below are what the tests used.

One entry, [L0033](ledger/fade.md), used a simpler version: the slope of the 20-bar line against the slope of the 25-bar line.

## The calculation in Python

```python
import numpy as np

def line_end(close, n):
    """Where a straight line fitted to the last n closes ends, at every bar."""
    close = np.asarray(close, float)
    out = np.full(len(close), np.nan)
    x = np.arange(n)
    for i in range(n - 1, len(close)):
        slope, start = np.polyfit(x, close[i - n + 1:i + 1], 1)
        out[i] = start + slope * (n - 1)
    return out

def zentrend(close, fast=20, slow=25, back=10):
    """Average change per bar of each line end over the last `back` bars."""
    lines = []
    for n in (fast, slow):
        end = line_end(close, n)
        change = np.full(len(end), np.nan)
        change[back:] = (end[back:] - end[:-back]) / back
        lines.append(change)
    return lines  # fast line, slow line
```

## What the tests found

None of these uses became a strong rule.

As a two-timeframe entry on about 470,000 signals it won 49.3 to 50.6 % of the time, which is a coin flip: see [L0002](ledger/trend.md). Adding a strong candle did not help: see [L0113](ledger/candle.md). A 5-minute long rule on NQ lost about $5 a trade over 2,859 replayed trades from October 2018 to August 2026. That same rule had looked very good in May 2026, because NQ was rallying: see [L0001](ledger/trend.md).

As a filter, the 15-minute version did not improve any of the rules it was tried on.

## The 9 full entries that use ZenTrend

- L0001 ZenTrend, 5-minute NQ long (earlier keeper): one market regime only
- L0002 Multi-timeframe curl (higher frame up, lower frame curls up): no edge
- L0113 Two-timeframe trend agreement plus bullish key-bar pullback: no edge
- L0215 Disagree: trade the flow when it opposes the price trend: one market regime only
- L0148 Regime gates on a 5-minute NQ trend long: one market regime only
- L0133 Other divergences: oscillators, MA slope, flow lines: no edge
- L0033 Mechanical 1-minute stretch scalp with 15-minute trend: no edge
- L0146 Do the entry filters destroy value? (control vs filtered): no edge
- L0149 Time-of-day filters as an edge source: did not hold out of sample
