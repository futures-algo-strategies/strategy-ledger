# Other markets

6 rejected ideas. Columns and units are explained in the README.

## L0316 · ES box break as a signal for NQ's box (and the reverse)

*entry · NQ; ES · 1-min and 5-min boxes · closed: costs eat the edge · 2026-10*

![Cross-market box break: buy this index inside its squeeze box when the other index breaks its own box upward](../charts/L0316.svg)

**Idea.** When one index breaks its squeeze box, trade the other index's box in the same direction.

**Test.** 503 NQ and ES days 2024-09 to 2026-10.

**Result.** The follower breaks the same way 69 to 72 % of the time (82 % on 5-minute boxes) but the bracket trade makes -$1.8 to -$3.2 a contract; the follower already sits most of the way to the break side.

**Verdict.** Co-movement, not a lead; the price already knows.

## L0317 · Short VIX futures in contango, hedged with ES

*entry · VX; ES · Daily · closed: no edge · 2026-10*

**Idea.** Be short the front VIX future whenever the second month is above the first, roll five days before expiry and hedge the equity exposure with ES.

**Test.** Settlement data 2018-11 to 2026-09, next-day fills, 36 cells against 20 random-exposure placebos and a pre-stated drawdown bar.

**Result.** +$74.7k over the span, 6 of 8 years, Sharpe 0.39, maximum drawdown $58.9k against a bar of $14.9k, and it beats only 2 of 20 placebos; 2022 lost $43.7k when both legs lost. All 36 cells fail.

**Verdict.** Timing short volatility by contango does not work here; the premium exists only as untimed exposure with crash risk.

## L0318 · 1-2 ATR fade zone on other futures

*market · NQ; ES; RTY; YM; GC; CL · 1-min · closed: costs eat the edge · 2026-11 · bar or data study*

*As reported, not re-verified: 40,000 trades*

**Idea.** Use a 1 to 2 ATR fade zone as a mechanical entry on other markets: fade the first 1-minute close 1 to 2 ATR from the 21-bar volume-weighted average, target 0.7 ATR, stop 1.5 ATR.

**Zones.** Not a higher-timeframe price zone. Here the zone is a distance from a moving average, measured in ATR (average true range), so it moves with price. [How zones are built](../zones.md)

**Test.** A screen on 1-minute bars 2023-01 to 2026-11 for six markets, about 40,000 trades each, with random-entry controls.

**Result.** Gross result was within 0.03 ATR a trade of zero in all six; net per micro in 2025-26 ran from -$0.84 (micro S&P) to -$1.42 (micro crude). Cost as a share of the target is 7% on MNQ against 18 to 50% elsewhere; the only hint was the S&P at +0.016 ATR gross in 2025-26.

**Verdict.** The zone itself is not an edge anywhere; no market is better than MNQ for these fades.

## L0319 · ATR stretch fade on US stocks

*market · US; STOCKS · Daily and 60-min · closed: no edge · 2026-11 · bar or data study*

*As reported, not re-verified: 4,085 trades*

**Idea.** Move the ATR fade to stocks: on daily bars fade a close 1 to 2 (or 2 or more) ATR from the 21-day volume-weighted average and exit back at the average; on 60-minute bars fade a stretch from session VWAP measured in average daily range.

**Test.** Top 500 stocks by dollar volume each year 2014-26, earnings windows excluded, two random-entry controls of 20 runs, four periods; the 60-minute version on 16 months.

**Result.** Daily 0 of 12 cells and hourly 0 of 8. Shorts lost everywhere (megacap 1 to 2 ATR t -2.13). The one lead, buying non-megacaps 2 or more ATR below the average, made +0.41 / -0.70 / +0.89 / +1.11 % a trade by period (4,085 trades, t +2.51) but failed 2019-22.

**Verdict.** Fading strength in stocks loses to momentum; the dip-buy lead is flattered by missing delisted names.

## L0320 · BTC multi-venue tape-flow fades

*study · BTC · 15-min to 24-hour · closed: no edge · 2026-11*

**Idea.** Fade Bitcoin's cumulative signed tape flow: fade the 24-hour flow, fade flow at 10:00 ET, look for absorption over 4 hours, and fade 15-minute flow crosses that go against the cumulative.

**Test.** 14-month backfill of Coinbase and Kraken trades (2025-09 to 2026-10), four pre-registered hypotheses on a holdout, after a 57-day exploratory look.

**Result.** 24-hour fade +4.8 basis points (t 0.4), 10:00 fade +1.8 (t 0.2), absorption correlation 0.002, cross fade -0.5. Every predictive correlation was 0.02 or less; same-window flow tracks price (r +0.36 to +0.64) but does not lead it.

**Verdict.** All four fades fail; the flow reading is descriptive only.

## L0321 · RTY / YM leading ES / NQ, or diverging and snapping back

*study · RTY; YM; ES; NQ · 1 to 30-min · closed: no edge · 2026-11*

**Idea.** Follow ES or NQ in the direction RTY or YM moved first, or fade a divergence between them.

**Test.** 1,742 common sessions 2019-01 to 2026-05, 12 pre-stated cells.

**Result.** 0 of 12 supported. Following is negative in all four pairs (RTY to NQ -2.7 basis points, t -2.8); snap-back is unstable (RTY against NQ +6.4 to 2022, -1.8 from 2023). At 1 minute the big contracts lead RTY, tiny.

**Verdict.** RTY and YM do not lead.
