# Levels and zones

46 rejected ideas. Columns and units are explained in the README.

## L0058 · Key-bar price levels as later support

*entry · RTY; NQ; ES; YM · 2-min · closed: no edge · 2026-06 · early quick simulation*

*As reported, not re-verified: 350,000 trades*

![Key-bar level: buy the first return to a key bar's high that holds](../charts/L0058.svg)

**Idea.** Treat a key bar's high, low, open and close as later support or resistance and enter on the first return that holds, with a target contract and a trailing runner.

**Test.** Snapshot simulation on 2-minute bars, four symbols, 16 variants of 310,000 to 350,000 trades each, 75/25 walk-forward.

**Result.** All eight long variants are slightly positive (+$7 to +$12 a trade), lows better than highs. Walk-forward shows it is per-symbol behaviour: only RTY is stable (+$10 to +$22 a trade in the test part); NQ faded, ES flipped, YM stayed negative. Short results were inflated by the simulator.

**Verdict.** Not a level effect; any sensible RTY long with a runner captures the same thing. Not adopted.

## L0059 · 18:00 Globex reopen gap fade

*entry · NQ; ES; RTY; YM · 3-min, held to the next 09:30 · closed: depends on a few outlier days · 2026-07 · early quick simulation*

*As reported, not re-verified: 10 trades*

![Evening gap fade: sell a gap up at the 18:00 reopen, hold to the next morning](../charts/L0059.svg)

**Idea.** Fade the gap between the 16:00 close and the 18:00 ET reopen of index futures, as an evening version of the morning gap fade; also tested an immediate gap-fill fade, a stop-and-reverse and a go-with-the-gap momentum control.

**Test.** About 1,300 sessions each on ES, NQ, RTY and YM with a buy-every-reopen drift control, drop-top-trades checks and per-year splits.

**Result.** Fading gap-ups lost everywhere (NQ -$79 to -$191 a trade). Buying gap-downs looked good (NQ +$213 a trade) but buying every reopen made +$135 a trade, the retest rule hurt, and without the top 10 trades NQ fell to about zero. Every immediate gap-fill cell was net negative and every positive stop-and-reverse cell was tail-driven.

**Verdict.** Null in every form; the apparent edge is overnight drift.

## L0060 · Bearish key bar crossing down into a zone, short

*entry · ES; NQ; RTY; YM · 3-min · retracted: data or code error · 2026-07 · early quick simulation*

*As reported, not re-verified: 17,000 trades*

![Zone cross short: sell when a bearish key bar crosses down into a pre-marked zone](../charts/L0060.svg)

**Idea.** Short when a bearish key bar crosses down into a higher-timeframe price zone.

**Zones.** Higher-timeframe zones: narrow price bands where the wicks of several earlier hourly candles ended at about the same price. [How zones are built](../zones.md)

**Test.** Simulation on about 17,000 trades, then an independent replication with placebo arms.

**Result.** First reported as +$21.19 a trade with 54.1 % wins; the short branch had its profit sign inverted. Corrected it is about -$21 a trade with 45.9 % wins, the same as any bearish key bar, and real zones equal shifted and random zones.

**Verdict.** Retracted: a sign bug, and the zone adds nothing.

## L0061 · Gap-down retest long (mirror)

*entry · ES; NQ · 3-min · closed: one market regime only · 2026-07 · early quick simulation*

![Gap-down retest: after a gap down extends by half the gap, buy the return to the open](../charts/L0061.svg)

**Idea.** Mirror of the gap-top retest: after a gap down extends half the gap lower, buy the return to the open.

**Test.** Snapshot simulation 2019 to 2026 on ES and NQ.

**Result.** Headline +$46 to +$93 a trade on ES and +$124 on NQ, but ES without 2025 falls to +$4 a trade with 2020, 2022 and 2023 negative, and NQ is negative in 2021 and 2022.

**Verdict.** All the profit is from the 2024 to 2026 market; the edge exists only on the gap-up short side.

## L0062 · Gap-up exhaustion fade

*entry · ES · 15-min and 60-min · closed: one market regime only · 2026-07 · early quick simulation*

*As reported, not re-verified: 226 trades*

![Gap-up exhaustion fade: sell the first red bar after the session high on a day that gapped up](../charts/L0062.svg)

**Idea.** Short a gap-up day once an exhaustion bar prints (a wick at the session high, the first red bar after the high, or a close below the prior bar's low), on the theory that a gap up is always retraced.

**Test.** ES 3-minute snapshots December 2019 to May 2026 (1,632 sessions) built into 15- and 60-minute bars, 108-combination sweep.

**Result.** Same-day gap fill is 92 percent for gaps under 0.1 percent but 17 percent for gaps over 1 percent. The wick-at-high fade loses $65 to $300 a trade in every configuration. The only positive cell (60-minute close below the prior low, target the prior day's open) made +$63 a trade on 226 trades, negative after dropping the top 10, and -$186 and -$161 a trade in 2021 and 2022.

**Verdict.** The theory is false; the one positive cell is a high-volatility regime bet carried by a few trades.

## L0063 · Key bar breaking a value-area boundary

*entry · ES; NQ; RTY; YM · 3-min · closed: no edge · 2026-07 · early quick simulation*

![Value-area break: buy when a strong up bar closes above the value-area high](../charts/L0063.svg)

**Idea.** Buy when a bullish key bar breaks up through the value-area low, point of control or value-area high (shorts mirrored), either at once or after the break extends and retests the boundary.

**Test.** 3-minute snapshots on four symbols: 41,029 breakout trades and 34,084 break-extend-retest trades in 24 variants.

**Result.** Breakout: -$15.03 a trade, 49.4 percent wins, every cell between 46 and 51.6 percent. Retest version: all variants between 47.6 and 51.6 percent wins. The snapshot data's supply and demand zone columns were found to be empty, so the literal zone version was not tested.

**Verdict.** Null for value-area boundaries.

## L0064 · Key bar touching a higher-timeframe price zone

*entry · ES; NQ; RTY; YM · 3-min · closed: no edge · 2026-07 · early quick simulation*

*As reported, not re-verified: 47.2 % wins*

![Key bar at a zone: buy the candle after a key bar touches a higher-timeframe price zone, target 1.5 ATR](../charts/L0064.svg)

**Idea.** When a 3-minute key bar touches a higher-timeframe price zone, enter on the next candle with a 1.5 ATR target or the next zone as target.

**Zones.** Higher-timeframe zones, two kinds: narrow price bands where the wicks of several earlier hourly candles ended at about the same price, and wider bands built the same way from daily highs and lows. [How zones are built](../zones.md)

**Test.** 110 files on four symbols against the same key-bar entry with no zone condition.

**Result.** At hourly-tier zones longs make -$14.93 a trade (47.2 % wins, 83k trades); the control with no zone makes -$14.45 (46.6 %, 470k trades). The next-zone target changes nothing.

**Verdict.** The zone touch carries no information.

## L0065 · Rejection and Heikin-Ashi reversal entries at another trader's zones

*entry · ES; NQ; RTY; YM · 2-min and 3-min · closed: depends on a few outlier days · 2026-07 · early quick simulation*

![Zone rejection: sell short when price pushes into a hand-drawn supply zone and is turned back](../charts/L0065.svg)

**Idea.** The same rejection entry, and a Heikin-Ashi reversal entry, at another trader's hand-curated zone files instead of generated zones.

**Zones.** Higher-timeframe zones marked by hand by another trader, not calculated by the method on the zones page. [How zones are built](../zones.md)

**Test.** Zone files covering 2024-01 to 2025-07 against shifted placebos.

**Result.** The hand-curated zones beat the placebo weakly (positive in 13 of 16 cells, best t 1.9 to 2.3) but every real cell is at or below breakeven. The NQ short at supply zones (+$72 to +$89 a trade on about 3,600 trades) turns negative without its top 25 trades. The Heikin-Ashi long (+$22 a trade on 2-minute) turns negative without its top 5 of 2,379 trades.

**Verdict.** A little location information, no tradeable edge; the headlines are a handful of outliers.

## L0066 · Short on a close down through a zone

*entry · NQ; ES; RTY; YM · 3-min and 5-min · closed: no edge · 2026-07 · early quick simulation*

*As reported, not re-verified: 33 % wins*

![Zone breakdown: sell short when a bar closes down through a zone with the Laguerre RSI below 0.5](../charts/L0066.svg)

**Idea.** Short when a bar closes down through a zone with the 15-minute Laguerre RSI below 0.5, optionally requiring empty space to the next zone below.

**Zones.** Higher-timeframe zones: narrow price bands where the wicks of several earlier hourly candles ended at about the same price. [How zones are built](../zones.md)

**Test.** Simulation against shifted-zone placebos on two timeframes.

**Result.** Real -$60 to -$71 a trade against placebo -$52 to -$64, 33 % wins; the room-below condition has no effect.

**Verdict.** Null; the zone framework is long-only and shorts cannot be quantified in it.

## L0067 · Strong-trend pullback into a higher-timeframe price zone

*entry · NQ; ES · n/a · closed: no edge · 2026-07 · early quick simulation*

![Trend join: buy a pullback into a zone while the 15-minute Laguerre RSI is above 0.65](../charts/L0067.svg)

**Idea.** Join a strong uptrend (15-minute Laguerre RSI above 0.65) on a pullback into a higher-timeframe price zone, with a ratcheting runner.

**Zones.** Higher-timeframe zones, two kinds: narrow price bands where the wicks of several earlier hourly candles ended at about the same price, and wider bands built the same way from daily highs and lows. [How zones are built](../zones.md)

**Test.** Two simulation versions against shifted-zone placebos.

**Result.** The runner prints +$218 to +$232 a trade on NQ, but the placebo runner makes +$119 to +$145, the real NQ win rate is below 50 % and ES is breakeven to negative for both real and placebo.

**Verdict.** Zones again equal the placebo; the profit is NQ's upward drift.

## L0068 · Value-area-high retest long

*entry · ES; NQ; RTY; YM · 3-min · closed: no edge · 2026-07 · early quick simulation*

*As reported, not re-verified: 7,934 trades · 34 % wins*

![Value-area-high retest: buy when a bar dips into the value-area high and closes back above it](../charts/L0068.svg)

**Idea.** Long when a 3-minute bar wicks into the value-area high of the volume profile and closes back above it while touching a low-volume node, with trend filters; 1.5 ATR stop, 3 ATR target and a trailing runner.

**Test.** Out-of-sample back-test 2019-2026 on the bot's own per-bar profile data with four ablation variants.

**Result.** The full rule makes -$20 a trade on 7,934 trades with 34 % wins; without the value-area condition -$16, without the low-volume node -$22, and a plain gated long -$18.

**Verdict.** The profile conditions add nothing over a gated long; the earlier profit on a simulated account was a few outliers.

## L0069 · Wick or key-bar rejection out of a zone

*entry · ES; NQ; RTY; YM · 2-min and 3-min · closed: no edge · 2026-07 · early quick simulation*

*As reported, not re-verified: 47,000 trades*

![Zone rejection: buy when a bar dips into a zone and closes back outside it](../charts/L0069.svg)

**Idea.** When a bar pierces a zone and closes back outside it, trade away from the zone.

**Zones.** Higher-timeframe zones: narrow price bands where the wicks of several earlier hourly candles ended at about the same price. [How zones are built](../zones.md)

**Test.** Real against shifted-zone arms on two timeframes and both directions, up to 47,000 trades an arm.

**Result.** Real and placebo differ by less than $10 a trade with inconsistent sign; longs sit at -$11 to $0 and shorts at -$40 to -$50 in both arms. Requiring the close back outside adds nothing over simply being in the zone.

**Verdict.** Null.

## L0070 · Bare retest-hold fade from a held extreme

*entry · SPY; ES; NQ · 1-min, 15 to 60 minute holds · retracted: data or code error · 2026-08*

![Retest-hold fade: buy when a flush low is retested and holds](../charts/L0070.svg)

**Idea.** After a flush to a new extreme that is retested within 3 to 90 minutes and holds, fade away from the held level with no flow conditions.

**Test.** All retests on SPY (about 2,900 events over 992 sessions), then pooled per-trade means and an ES and NQ translation on 5 years of 1-minute data with a 9-configuration bracket grid.

**Result.** Day-mean statistics showed +2.20 basis points long and +4.04 short, but pooled per-trade means were -1.6 and -2.5 basis points, and ES and NQ showed the same signature (ES long day t +6.4 but pooled -2.1 basis points). Bracket exits were negative across the grid.

**Verdict.** Retracted as a day-mean aggregation artifact; the family is closed on SPY, ES and NQ.

## L0071 · Do wick-tip zones attract or reject price (event study)

*study · NQ; ES · 5-, 15- and 30-min · closed: no edge · 2026-08*

**Idea.** Wick-tip zones are bands built from clusters of hourly wick tips. Test the mechanism directly: does price reject at a zone edge, or travel to the next zone, more than at a fake level; for hourly zones, daily mega-zones and another trader's hand-curated zone files.

**Zones.** Higher-timeframe zones of three kinds: narrow price bands where the wicks of several earlier hourly candles ended at about the same price; wider bands from daily highs and lows; and zones marked by hand by another trader. [How zones are built](../zones.md)

**Test.** About 350,000 zone-edge touches and 170,000 confirmed breakouts, conditioned on how price approached, against half-gap-shifted and random-level placebos.

**Result.** Real zones and both placebos are indistinguishable on forward returns, rejection odds and penetration depth. The chance of reaching the next zone before returning is 0.642 real against 0.640 and 0.636 for placebos and depends only on the distance in ATR. On daily zones the centre line rejects as well as the edges. The hand-curated files are placebo-equal in both eras.

**Verdict.** Rejections and travel are real but any line set with the same spacing shows them; nothing zone-derived deserves a strategy test.

## L0072 · Indicator zone plus a fresh flow bull cross

*gate · ES; NQ · n/a · closed: depends on a few outlier days · 2026-08*

![Zone plus flow cross: buy just above a rebuilt price zone when the tape-flow lines have just crossed up](../charts/L0072.svg)

**Idea.** Take longs near or just above a higher-timeframe price zone rebuilt from an indicator's formula when the SPY signed tape flow has just made a bull cross.

**Zones.** Higher-timeframe zones, two kinds: narrow price bands where the wicks of several earlier hourly candles ended at about the same price, and wider bands built the same way from daily highs and lows. [How zones are built](../zones.md)

**Test.** Zones rebuilt from the indicator's formula: first 26 sessions and 1,919 trades, then five years with walk-forward zones on two entry populations.

**Result.** Near-zone plus fresh cross makes +$28.6 a contract on 386 trades, but being inside the zone loses $24.9, the whole effect is one distance band away from the zone, and dropping the 10 best trades turns it to -$14.1. On five years ES shows a clean support gradient and NQ inverts it.

**Verdict.** The zone adds nothing; a gradient on one symbol that the other reverses is noise.

## L0073 · Laguerre RSI curl dip into a wick-cluster zone

*entry · NQ; ES; RTY; YM · 5-min · retracted: depends on a few outlier days · 2026-08*

![Curl dip into a zone: buy when the Laguerre RSI curls up as a bar's low dips into a wick-cluster zone](../charts/L0073.svg)

**Idea.** Long when a higher-timeframe Laguerre RSI reads up, the 5-minute Laguerre RSI curls up from a low reading, and the 5-minute bar's low dips into a wick-cluster zone; first target 3 ATR, stop 1.5 ATR, then a trailing runner.

**Zones.** Higher-timeframe zones: narrow price bands where the wicks of several earlier hourly candles ended at about the same price. [How zones are built](../zones.md)

**Test.** Snapshot simulation 2019-2026 with a shifted-zone placebo, then market-replay runs on the trading platform: a paired real-against-placebo wave over 9 quarters and a 5-window replay across market regimes.

**Result.** Simulation: 7,869 trades, 53.2 % wins, +$14.4 a trade, beating the shifted-zone placebo in both halves. Replay: real zones +$28.9 against placebo -$17.9 a trade over 9 quarters, but t is 0.68 and removing one quarter turns the difference to -$5.6. The 5-window replay of the runner version: 321 trades, mean -$149, median -$165, 33.6 % wins. One ES replay quarter: 67 trades at -$166.79.

**Verdict.** The first zone edge to survive a placebo in simulation did not express in real replay: a long-beta tail lottery with a losing median trade. Shelved.

## L0074 · Level-entry 2-minute ES short: always-on instance against a switched one

*study · ES · 2-min · closed: data or code error · 2026-08*

**Idea.** Explain why the always-on control instance of the ES short level entry looked profitable while an identically configured instance that was switched on and off lost.

**Test.** Settings comparison, day-coverage analysis and entry matching between the two instances since July 2026 and in March.

**Result.** The settings are functionally identical. About three quarters of the gap is uptime selection: the control made +$17.7 a contract on days the other instance was dark, and on common days both lost (-$23.9 against -$12.7). Identically configured instances shared only 31 of 51 entries.

**Verdict.** The control instance's lifetime profit was earned when the other was off; the leg loses whenever it has been run, and it was never validated out of sample.

## L0075 · Level-rejection short on 2-minute NQ (simulated-account control)

*entry · NQ · 2-min · closed: one market regime only · 2026-08*

![Level rejection: sell short when price pokes up to a level and is turned back](../charts/L0075.svg)

**Idea.** Short side of the level-rejection entry on 2-minute NQ bars, which looked good on a simulated-account control run; a time-of-day filter was also tried.

**Test.** Simulated-account trades March to June 2026 (249 trades) against a 2022 to 2025 back-test of about 4,300 trades.

**Result.** Simulated account: +$23.73 a trade, but -$7.53 after dropping the top 10 trades. Back-test: negative every year (-$2 to -$23 a trade) with the win rate pinned near 40 percent. The best in-sample hour (+$145 a trade) is flat out of sample. A later clean read put it at +$14 a trade.

**Verdict.** A mirage seen only on the simulated account, from the falling second-quarter 2026 market; the hour filter is overfit.

## L0076 · Narrow value-area gate on the EMA 8/21 cross

*gate · NQ; ES; RTY; YM · 2-min · retracted: data or code error · 2026-08 · replay engine*

![Value-area gate: take the EMA 8/21 cross only when the session's value area is narrow](../charts/L0076.svg)

**Idea.** Take the EMA 8/21 cross only when the session volume profile's value area is narrow (width in the lowest third of recent readings).

**Test.** 122-window replay-engine campaign with a rate-matched random-keep control, then an hour-matched control.

**Result.** The gate showed NQ +$337.51 a contract (n 302, 8 of 9 years) and passed placebo and dose-response, but 66.6% of the net was the 18:00 ET hour; the ungated strategy in the same hour made +$740.64 a contract against the gated +$665.48.

**Verdict.** Withdrawn: the gate was an hour filter in disguise, because the profile is mechanically narrow just after the reopen.

**Replay runs.** Every replay-engine run tied to this idea, computed for this edition: one contract a trade, after $3.98 a round trip, whole trade list. "Windows" is the number of contract periods in the list. See the README for the definitions. The viewer (`index.html`) shows a board and an equity curve for each row.

| Run | Market | Windows | Trades | Wins | Net P&L | $ a trade | Profit factor | Sharpe | Max drawdown | Avg win | Avg loss | Largest win | Largest loss | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Chop-filtered EMA 8/21 cross, narrowest-third gate (first run) | NQ | 31 | 238 | 36 % | +$30,148 | +$127 | 1.61 | 0.86 | -$6,365 | +$924 | -$324 | +$4,201 | -$694 | +2.46 |
| Chop-filtered EMA 8/21 cross, narrowest-third gate (first run) | ES | 31 | 226 | 38 % | +$23,788 | +$105 | 1.85 | 1.04 | -$3,764 | +$594 | -$200 | +$2,821 | -$854 | +2.97 |
| Chop-filtered EMA 8/21 cross, narrowest-third gate (first run) | YM | 30 | 256 | 34 % | +$5,931 | +$23 | 1.25 | 0.45 | -$2,876 | +$346 | -$140 | +$1,736 | -$394 | +1.25 |
| Chop-filtered EMA 8/21 cross, narrowest-third gate (first run) | RTY | 30 | 312 | 39 % | +$19,103 | +$61 | 1.75 | 1.05 | -$2,265 | +$366 | -$135 | +$2,121 | -$609 | +2.89 |
| EMA 8/21 cross, narrowest-third gate, 0.75 ATR stop | NQ | 31 | 299 | 27 % | +$95,485 | +$319 | 3.01 | 1.40 | -$4,169 | +$1,789 | -$217 | +$9,046 | -$819 | +4.05 |
| EMA 8/21 cross, narrowest-third gate, 0.75 ATR stop | ES | 31 | 273 | 28 % | +$71,813 | +$263 | 4.02 | 1.56 | -$2,327 | +$1,258 | -$121 | +$5,759 | -$854 | +4.56 |
| EMA 8/21 cross, narrowest-third gate, 0.75 ATR stop | YM | 30 | 337 | 25 % | +$18,984 | +$56 | 1.77 | 1.03 | -$2,710 | +$513 | -$98 | +$2,416 | -$429 | +2.91 |
| EMA 8/21 cross, narrowest-third gate, 0.75 ATR stop | RTY | 30 | 332 | 27 % | +$25,729 | +$77 | 2.36 | 1.07 | -$1,726 | +$497 | -$78 | +$6,191 | -$534 | +2.95 |
| EMA 8/21 cross, no chop filter, narrowest-third gate (first run) | NQ | 31 | 3,940 | 34 % | +$42,934 | +$11 | 1.06 | 0.47 | -$22,202 | +$611 | -$294 | +$4,201 | -$1,529 | +1.33 |
| EMA 8/21 cross, no chop filter, narrowest-third gate (first run) | ES | 31 | 4,217 | 33 % | +$14,091 | +$3 | 1.03 | 0.25 | -$21,908 | +$369 | -$176 | +$2,821 | -$854 | +0.73 |
| EMA 8/21 cross, no chop filter, narrowest-third gate (first run) | YM | 30 | 3,917 | 33 % | -$18,085 | -$5 | 0.94 | -0.53 | -$25,790 | +$238 | -$122 | +$1,736 | -$669 | -1.51 |
| EMA 8/21 cross, no chop filter, narrowest-third gate (first run) | RTY | 30 | 4,689 | 34 % | +$21,558 | +$5 | 1.05 | 0.47 | -$13,852 | +$268 | -$134 | +$2,121 | -$609 | +1.31 |
| EMA 8/21 cross, value-area width below 15th percentile | NQ | 31 | 149 | 34 % | +$22,252 | +$149 | 1.67 | 0.71 | -$5,481 | +$1,108 | -$335 | +$4,201 | -$694 | +2.02 |
| EMA 8/21 cross, value-area width below 15th percentile | ES | 31 | 132 | 43 % | +$25,087 | +$190 | 2.64 | 1.17 | -$2,305 | +$708 | -$204 | +$2,821 | -$854 | +3.43 |
| EMA 8/21 cross, value-area width below 15th percentile | YM | 30 | 166 | 32 % | +$6,199 | +$37 | 1.39 | 0.52 | -$2,301 | +$406 | -$140 | +$1,736 | -$394 | +1.44 |
| EMA 8/21 cross, value-area width below 15th percentile | RTY | 30 | 188 | 44 % | +$19,602 | +$104 | 2.29 | 1.16 | -$2,265 | +$424 | -$143 | +$2,121 | -$609 | +3.19 |
| EMA 8/21 cross, value-area width below 25th percentile | NQ | 31 | 205 | 34 % | +$23,764 | +$116 | 1.55 | 0.72 | -$5,711 | +$972 | -$318 | +$4,201 | -$694 | +2.05 |
| EMA 8/21 cross, value-area width below 25th percentile | ES | 31 | 189 | 38 % | +$23,198 | +$123 | 1.99 | 1.03 | -$3,144 | +$648 | -$201 | +$2,821 | -$854 | +2.96 |
| EMA 8/21 cross, value-area width below 25th percentile | YM | 30 | 219 | 32 % | +$5,308 | +$24 | 1.25 | 0.42 | -$2,786 | +$368 | -$141 | +$1,736 | -$394 | +1.16 |
| EMA 8/21 cross, value-area width below 25th percentile | RTY | 30 | 255 | 42 % | +$20,470 | +$80 | 2.01 | 1.15 | -$2,265 | +$385 | -$137 | +$2,121 | -$609 | +3.18 |
| EMA 8/21 cross, value-area width below 50th percentile | NQ | 31 | 324 | 34 % | +$23,750 | +$73 | 1.35 | 0.65 | -$7,687 | +$846 | -$319 | +$4,201 | -$694 | +1.83 |
| EMA 8/21 cross, value-area width below 50th percentile | ES | 31 | 276 | 37 % | +$23,139 | +$84 | 1.68 | 0.98 | -$4,730 | +$557 | -$198 | +$2,821 | -$854 | +2.78 |
| EMA 8/21 cross, value-area width below 50th percentile | YM | 30 | 343 | 34 % | +$6,470 | +$19 | 1.21 | 0.44 | -$3,606 | +$328 | -$139 | +$1,736 | -$454 | +1.24 |
| EMA 8/21 cross, value-area width below 50th percentile | RTY | 30 | 415 | 38 % | +$19,568 | +$47 | 1.59 | 1.03 | -$3,881 | +$339 | -$129 | +$2,121 | -$609 | +2.83 |
| EMA 8/21 cross, value-area width below 70th percentile | NQ | 31 | 408 | 35 % | +$25,631 | +$63 | 1.30 | 0.66 | -$8,106 | +$781 | -$316 | +$4,201 | -$694 | +1.88 |
| EMA 8/21 cross, value-area width below 70th percentile | ES | 31 | 345 | 37 % | +$21,989 | +$64 | 1.52 | 0.90 | -$4,254 | +$506 | -$194 | +$2,821 | -$854 | +2.57 |
| EMA 8/21 cross, value-area width below 70th percentile | YM | 30 | 428 | 35 % | +$8,107 | +$19 | 1.22 | 0.53 | -$3,488 | +$299 | -$134 | +$1,736 | -$454 | +1.47 |
| EMA 8/21 cross, value-area width below 70th percentile | RTY | 30 | 551 | 35 % | +$13,487 | +$24 | 1.29 | 0.68 | -$5,101 | +$309 | -$128 | +$2,121 | -$609 | +1.87 |
| Second pass: narrowest-third gate plus a trend-persistence cap | NQ | 31 | 155 | 27 % | +$58,268 | +$376 | 3.43 | 1.09 | -$2,310 | +$1,958 | -$212 | +$9,046 | -$819 | +3.17 |
| Second pass: width below 15th percentile, 0.75 ATR stop | NQ | 31 | 193 | 28 % | +$92,772 | +$481 | 3.97 | 1.37 | -$2,678 | +$2,340 | -$223 | +$9,046 | -$819 | +4.01 |
| Second pass: width below 15th percentile, 0.75 ATR stop | ES | 31 | 174 | 32 % | +$73,245 | +$421 | 6.10 | 1.59 | -$1,291 | +$1,593 | -$121 | +$5,759 | -$854 | +4.74 |
| Second pass: width below 15th percentile, 0.75 ATR stop | YM | 30 | 219 | 26 % | +$19,088 | +$87 | 2.25 | 1.15 | -$2,162 | +$592 | -$95 | +$2,416 | -$394 | +3.27 |
| Second pass: width below 15th percentile, 0.75 ATR stop | RTY | 30 | 202 | 31 % | +$25,171 | +$125 | 3.18 | 1.07 | -$1,726 | +$592 | -$82 | +$6,191 | -$534 | +2.98 |
| Second pass: width below 25th percentile, 0.75 ATR stop | NQ | 31 | 257 | 27 % | +$95,722 | +$372 | 3.40 | 1.41 | -$3,556 | +$1,937 | -$213 | +$9,046 | -$819 | +4.11 |
| Second pass: width below 25th percentile, 0.75 ATR stop | ES | 31 | 233 | 28 % | +$72,410 | +$311 | 4.63 | 1.57 | -$1,765 | +$1,421 | -$119 | +$5,759 | -$854 | +4.63 |
| Second pass: width below 25th percentile, 0.75 ATR stop | YM | 30 | 286 | 26 % | +$17,432 | +$61 | 1.84 | 1.01 | -$2,629 | +$523 | -$98 | +$2,416 | -$429 | +2.86 |
| Second pass: width below 25th percentile, 0.75 ATR stop | RTY | 30 | 271 | 29 % | +$25,941 | +$96 | 2.68 | 1.09 | -$1,726 | +$530 | -$80 | +$6,191 | -$534 | +3.01 |
| Second pass: width below 50th percentile, 0.75 ATR stop | NQ | 31 | 401 | 24 % | +$89,974 | +$224 | 2.40 | 1.29 | -$5,813 | +$1,606 | -$210 | +$9,046 | -$819 | +3.71 |
| Second pass: width below 50th percentile, 0.75 ATR stop | ES | 31 | 342 | 26 % | +$73,251 | +$214 | 3.37 | 1.56 | -$2,581 | +$1,158 | -$123 | +$5,759 | -$854 | +4.49 |
| Second pass: width below 50th percentile, 0.75 ATR stop | YM | 30 | 440 | 24 % | +$18,174 | +$41 | 1.56 | 0.94 | -$4,154 | +$467 | -$97 | +$2,416 | -$454 | +2.63 |
| Second pass: width below 50th percentile, 0.75 ATR stop | RTY | 30 | 439 | 26 % | +$27,133 | +$62 | 2.12 | 1.10 | -$2,290 | +$446 | -$75 | +$6,191 | -$534 | +3.04 |
| Chop-filtered EMA 8/21 cross, no gate (first run) (base rule) | NQ | 31 | 515 | 35 % | +$27,215 | +$53 | 1.27 | 0.66 | -$7,901 | +$724 | -$305 | +$4,201 | -$694 | +1.88 |
| Chop-filtered EMA 8/21 cross, no gate (first run) (base rule) | ES | 31 | 454 | 36 % | +$20,756 | +$46 | 1.39 | 0.81 | -$4,913 | +$458 | -$183 | +$2,821 | -$854 | +2.33 |
| Chop-filtered EMA 8/21 cross, no gate (first run) (base rule) | YM | 30 | 570 | 36 % | +$6,971 | +$12 | 1.15 | 0.43 | -$3,967 | +$271 | -$131 | +$1,736 | -$574 | +1.19 |
| Chop-filtered EMA 8/21 cross, no gate (first run) (base rule) | RTY | 30 | 741 | 34 % | +$12,966 | +$17 | 1.22 | 0.60 | -$6,743 | +$284 | -$123 | +$2,121 | -$609 | +1.66 |
| EMA 8/21 cross, no chop filter, no gate (first run) (base rule) | NQ | 31 | 10,455 | 34 % | +$61,609 | +$6 | 1.03 | 0.45 | -$30,620 | +$554 | -$283 | +$4,201 | -$1,529 | +1.28 |
| EMA 8/21 cross, no chop filter, no gate (first run) (base rule) | ES | 31 | 10,688 | 33 % | -$9,126 | -$1 | 0.99 | -0.11 | -$33,384 | +$329 | -$165 | +$2,821 | -$854 | -0.33 |
| EMA 8/21 cross, no chop filter, no gate (first run) (base rule) | YM | 30 | 9,871 | 33 % | -$61,387 | -$6 | 0.92 | -1.21 | -$67,785 | +$216 | -$116 | +$1,736 | -$669 | -3.42 |
| EMA 8/21 cross, no chop filter, no gate (first run) (base rule) | RTY | 30 | 11,482 | 34 % | -$48,873 | -$4 | 0.95 | -0.80 | -$66,862 | +$230 | -$123 | +$2,121 | -$609 | -2.22 |
| EMA 8/21 cross, random keep at a matched rate (control) | NQ | 31 | 242 | 33 % | +$18,757 | +$78 | 1.41 | 0.63 | -$5,852 | +$802 | -$280 | +$4,201 | -$694 | +1.78 |
| EMA 8/21 cross, random keep at a matched rate (control) | ES | 31 | 256 | 37 % | +$12,144 | +$47 | 1.44 | 0.67 | -$5,728 | +$425 | -$172 | +$2,821 | -$391 | +1.94 |
| EMA 8/21 cross, random keep at a matched rate (control) | YM | 30 | 288 | 34 % | +$2,034 | +$7 | 1.08 | 0.17 | -$3,345 | +$275 | -$133 | +$1,736 | -$574 | +0.49 |
| EMA 8/21 cross, random keep at a matched rate (control) | RTY | 30 | 331 | 38 % | +$11,198 | +$34 | 1.43 | 0.74 | -$3,181 | +$299 | -$125 | +$2,091 | -$534 | +2.05 |
| Second pass: random keep at a matched rate (control) | NQ | 31 | 302 | 24 % | +$65,938 | +$218 | 2.45 | 1.18 | -$5,452 | +$1,526 | -$199 | +$7,921 | -$819 | +3.40 |
| Second pass: random keep at a matched rate (control) | ES | 31 | 313 | 29 % | +$59,442 | +$190 | 3.43 | 1.44 | -$2,839 | +$922 | -$110 | +$5,759 | -$366 | +4.20 |
| Second pass: random keep at a matched rate (control) | YM | 30 | 355 | 20 % | +$1,507 | +$4 | 1.05 | 0.10 | -$5,046 | +$413 | -$96 | +$2,316 | -$574 | +0.28 |
| Second pass: random keep at a matched rate (control) | RTY | 30 | 342 | 24 % | +$10,549 | +$31 | 1.58 | 0.76 | -$2,799 | +$356 | -$70 | +$2,091 | -$534 | +2.10 |


## L0077 · Edges of completed 15/30/60-minute bars as levels

*study · ES; NQ; RTY; YM · 1-min events on 15/30/60-min bars · closed: no edge · 2026-09 · replay engine*

**Idea.** Treat the high and low of the last completed 15-, 30- or 60-minute bar as support, resistance, trigger or fade lines for lower-timeframe entries.

**Test.** Pre-registered event study on 1-minute bars, four symbols, 2019-10 to 2026-08: 17.9 million edge events and 0.34 million pivot events against shifted-level and matched-approach controls.

**Result.** ES edges pause price (hold rate 5 to 7 points above both controls) but the 30-minute excursion excess is zero; the other symbols show nothing. Breaks of the last bar's edge fail 66 to 78 percent of the time within 30 minutes, below cost. 0 of 12 and 0 of 16 cells pass.

**Verdict.** Null; the replay-engine phase was never launched.

## L0078 · Key bar at a level

*entry · NQ; ES; YM; RTY; GC · 1-min and 2-min · closed: costs eat the edge · 2026-09 · replay engine*

*As reported, not re-verified: 4,409 trades*

![Key bar at a level: buy a large bar that forms off a level, with a small target and a wide stop](../charts/L0078.svg)

**Idea.** Enter on a key bar that forms off a level, with a small target and a wide stop; a later variant gated the 2-minute shorts on a chop and trend-strength regime.

**Test.** Platform bar back-tests September 2025 to March 2026 (6,845 and 4,045 NQ trades), a forward run on a simulated account from 2026-06-17, a regime-gate walk-forward, and replay-engine scoring on 25 windows a symbol.

**Result.** Back-test: 1-minute -$4.9 a trade at 73.4 percent wins, 2-minute -$6.4 at 73.8 percent. On a simulated account since the start: -$60,022 over 4,409 trades, with every hot stretch traced to NQ shorts in a falling market. The regime gate cut the holdout loss from -$24.9 to -$8.4 a trade but stayed negative. Replay engine forward: negative on all four symbols (-$2.97 to -$14.32 a contract).

**Verdict.** A high-win-rate, negative-expectancy entry; shelved.

**Replay runs.** Every replay-engine run tied to this idea, computed for this edition: one contract a trade, after $3.98 a round trip, whole trade list. "Windows" is the number of contract periods in the list. See the README for the definitions. The viewer (`index.html`) shows a board and an equity curve for each row.

| Run | Market | Windows | Trades | Wins | Net P&L | $ a trade | Profit factor | Sharpe | Max drawdown | Avg win | Avg loss | Largest win | Largest loss | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Key bar off a level, no level filter, 2-minute bars | NQ | 31 | 4,028 | 63 % | -$27,296 | -$7 | 0.93 | -0.70 | -$32,670 | +$136 | -$246 | +$836 | -$1,994 | -2.00 |
| Key bar off a level, no level filter, 2-minute bars | ES | 31 | 1,049 | 62 % | -$6,000 | -$6 | 0.92 | -0.41 | -$7,400 | +$107 | -$191 | +$409 | -$791 | -1.18 |
| Key bar off a level, no level filter, 2-minute bars | YM | 30 | 1,871 | 61 % | -$19,562 | -$10 | 0.78 | -1.53 | -$19,562 | +$61 | -$122 | +$341 | -$549 | -4.30 |
| Key bar off a level, no level filter, 2-minute bars | RTY | 30 | 1,822 | 62 % | -$13,202 | -$7 | 0.82 | -1.24 | -$14,737 | +$53 | -$107 | +$346 | -$724 | -3.45 |


## L0079 · Replay of the 2024 versions of a zone bot

*study · NQ; ES; RTY; GC · 2- to 5-min · closed: no edge · 2026-09*

**Idea.** Replay the archived 2024 versions of a zone bot (a key bar through a hand-drawn supply zone, then a limit pullback entry) with their saved settings, to learn which version or feature earned in the good months of 2024.

**Zones.** Higher-timeframe zones marked by hand by another trader, not calculated by the method on the zones page. [How zones are built](../zones.md)

**Test.** 152 archived builds compiled and run on NQ long and short settings across selection and holdout eras with real against shifted zones (6,161 of 6,384 jobs usable); fidelity against the 2024 simulated accounts was reached on only one instance.

**Result.** 0 of 437 holdout pairs pass the registered gate. Pooled holdout per contract: longs +$49.56 and +$25.13 on the two long settings, shorts -$29.23. The zone effect is positive in 433 of 874 cells. A split that seemed to favour real zones flipped in the other era and was withdrawn.

**Verdict.** No version carries a zone edge; the 2024 results are explained by a long-biased bot at size in a rally, and the fidelity bar was never met.

## L0080 · The 2024 zone bot on generated and authored zones, all symbols

*study · ES; NQ; RTY; YM · 3- to 5-min · closed: one market regime only · 2026-09 · replay engine*

**Idea.** Run the same archived builds of a zone-trading bot on machine-generated zones frozen before the open and on the authored zones, on four symbols, real zones against shifted ones.

**Zones.** Higher-timeframe zones from two sources: calculated ones (narrow price bands where the wicks of several earlier hourly candles ended at about the same price) and zones marked by hand by another trader. [How zones are built](../zones.md)

**Test.** 25,536 replay-engine jobs (152 versions, two long settings, 42 segments), then a 3-minute authored-NQ pass of 3,648 jobs.

**Result.** Holdout era: ES generated zones +$24.8 against -$1.8 shifted (33 gated cells) and ES authored +$48.8 against -$28.8 (3 cells); NQ null; RTY and YM about zero. The selection era is flat for every arm. The 3-minute NQ pass: holdout +$11.4 against -$23.5 with no gated cells, selection -$47.9 against -$1.5.

**Verdict.** An ES zone effect in one era only; no chart or zone source reproduces the 2024 results and the programme is closed.

## L0081 · Volume-profile proximity filters on 181 strategies

*gate · NQ; ES; YM; RTY · n/a · closed: no edge · 2026-09*

![Profile filter: keep or skip a strategy's trade by where it sits against the prior session's volume-profile levels](../charts/L0081.svg)

**Idea.** Filter each strategy's trades by where the entry sits against the prior session's profile: near the point of control, value edges, volume nodes or prior high and low, room to the next level, and position inside value.

**Test.** All 181 strategies of an in-house strategy set on four symbols 2018-2026: pick a filter on 2018-22, confirm on 2023 onward, and run random filters through the same procedure.

**Result.** 19 filters pass; the same procedure on random filters gives 18 (95th percentile 25).

**Verdict.** Null against an honest chance baseline.

## L0082 · Automatic trend lines and regression midlines

*entry · NQ; ES · 15-min lines, 1-min entries · closed: no edge · 2026-10 · bar or data study*

![Automatic trend line: buy a touch of a rising line that was frozen at the prior close](../charts/L0082.svg)

**Idea.** Mechanical stand-ins for a hand-drawn trend line: a regression line or pivot-to-pivot trend line frozen at the prior close and extended through the next session, plus a rolling regression midline. Buy a touch of a rising line, or fade a 2 to 3 ATR stretch back to the line; also checked as a filter on the trend rules.

**Test.** NQ and ES 1-minute bars 2018-10 to 2026-09, 44 pre-stated cells a symbol, with flat-line, displaced-line, plain-average and flipped-side controls.

**Result.** 0 of 44 cells passed on either symbol. Touch trades with a scalp exit made -$92 to +$52 a trade on NQ and -$37 to +$11 on ES; fades to the line made -$61 to +$10 on NQ and -$16 to +$27 on ES; displaced and flat control lines did as well or better, and the filter had no consistent sign across NQ and ES.

**Verdict.** Mechanical trend lines and regression midlines carry no edge as support, as a fade target or as a filter.

## L0083 · ES recovered-breakdown long as an hourly binary

*entry · ES; YM; RTY · Hourly · closed: did not hold out of sample · 2026-10*

![Recovered breakdown: after price breaks a level and climbs back above it, bet the hour closes higher](../charts/L0083.svg)

**Idea.** After ES breaks down and recovers, bet the hour closes higher (an hourly yes/no contract).

**Test.** Replication on YM and RTY against controls.

**Result.** YM and RTY fall below the control in 2025-26.

**Verdict.** Fails replication on fresh markets; closed.

## L0084 · Fading low-volume, anti-trend and squeeze breakouts

*entry · NQ; ES · 5-min · closed: no edge · 2026-10*

*As reported, not re-verified: 40 trades*

![Low-volume breakout fade: sell a break of the 20-bar high that comes on low volume](../charts/L0084.svg)

**Idea.** Fade breakouts that come on low volume, against the trend, or against the trend out of a squeeze; or join the others.

**Test.** 20-bar breaks and pooled key-level breaks on NQ and ES, two periods.

**Result.** NQ fades lose $14 to $65 a trade; the squeeze anti-trend fade loses $62 and $185. Joins are thin positives only (squeeze level-break join +$22 / +$76 at 40 trades a year).

**Verdict.** Low volume does not make a breakout fail; nothing passes.

## L0085 · Fair-value gaps sorted by how thin the volume is

*gate · NQ; ES · Multi-timeframe · closed: no edge · 2026-10*

![Fair-value gap retrace: prefer three-bar gaps that formed on thin volume](../charts/L0085.svg)

**Idea.** Prefer fair-value gaps (three-bar price gaps) that formed on thin volume, on the idea that the gap retrace is a thin-volume effect.

**Test.** Gap retraces split by the volume inside the gap on every timeframe and market tested.

**Result.** Thinner gaps do worse than thicker ones everywhere.

**Verdict.** The 15-minute gap retrace is not a thin-volume effect.

## L0086 · False-breakout fade of yesterday's and overnight highs/lows

*entry · NQ; ES · Intraday · closed: no edge · 2026-10*

![False-breakout fade: sell a break above yesterday's high, betting that it fails](../charts/L0086.svg)

**Idea.** Fade a break of yesterday's or the overnight high or low, alone or when the footprint shows delta against the break, thin volume or low efficiency.

**Test.** Tape 2018-10 to 2026-09 on NQ and ES with pre-stated bars; another trader's minute-bar versions run in parallel.

**Result.** Bar-only -$12 a trade on NQ; with delta against -$62, thin -$71, low efficiency -$11, both -$96. The other trader's versions agreed.

**Verdict.** Fail; a false break is identifiable only after it fails.

## L0087 · High-volume-node first-touch fade on today's profile

*entry · NQ; ES · n/a · closed: did not hold out of sample · 2026-10*

![High-volume node fade: sell the first return to the price where most of today's volume traded](../charts/L0087.svg)

**Idea.** Fade the first touch of a high-volume price node on the developing session volume profile.

**Test.** NQ and ES, train and test periods, against shifted levels with 20 seeds.

**Result.** NQ test +$19 a trade (beats 20 of 20 shifted levels) but NQ train -$19 and ES -$20.

**Verdict.** Positive only on NQ since 2023; not a lead.

## L0088 · Jump between pivot clusters (wick off one, target next)

*entry · NQ; ES; CL; GC · 3-min · closed: no edge · 2026-10*

*As reported, not re-verified: 90,000 trades*

![Pivot clusters: buy a wick off one cluster of swing pivots and target the next cluster](../charts/L0088.svg)

**Idea.** When a 3-minute bar wicks into a cluster of recent swing pivots and closes beyond it, enter and target the near edge of the next cluster, with the stop behind the cluster; a follow-up rides a squeeze out of a cluster with a stepped stop.

**Test.** NQ, ES, crude and gold 2019-2026, 20,000 to 90,000 trades a symbol, against the same brackets at week-shifted times (20 seeds).

**Result.** All symbols lose $13 to $31 a trade after costs. Seeds beaten by period are inconsistent (NQ 1 / 7 / 19 of 20). Target-hit rate falls with distance as a random walk predicts (58 % inside 1 ATR, 9 % beyond 4 ATR). The squeeze-ride version loses $8 to $35 a trade.

**Verdict.** Pivot clusters are not support or resistance in any usable sense.

## L0089 · Look above/below and fail at a daily level map

*entry · NQ; ES · 5-min, intraday · closed: no edge · 2026-10*

![Look above and fail: sell when price pokes through the prior-day high and closes back under it](../charts/L0089.svg)

**Idea.** Fade a poke through a level (prior-day high or low, overnight high or low, prior-day profile levels, prior week) once price closes back inside, with a tight stop just beyond the level, in the style of a well-known price-action educator, as implemented here.

**Test.** 12-level daily map on NQ and ES, 2018 to 2026, with shifted fake-level maps as the control.

**Result.** NQ +$3, +$4 and +$34 a trade (t 0.7) and ES -$44, -$18 and -$25; the 1:1 version and a 15-minute confirmation were worse. Fake maps with shifted levels did as well or better, and no level family was positive in both halves.

**Verdict.** The levels carry nothing mechanically as implemented here; this does not speak to another trader's discretionary results.

## L0090 · Market-profile day rules (80 % rule and others)

*entry · NQ; ES · Day · closed: no edge · 2026-10*

*As reported, not re-verified: 32 trades*

![One of the market-profile rules: fade the value-area edge back to the point of control](../charts/L0090.svg)

**Idea.** Day-structure rules from market profile: the 80 % rule, acceptance outside value, value migration, initial-balance break, the untested point of control as a magnet, and fading the value edge back to the point of control.

**Test.** The same profile build and pass standard as the companion level test.

**Result.** As implemented here, the 80 % rule makes -$148 and -$218 a trade on NQ; all the others fail on both markets. One post-hoc lead: value-migration longs on NQ at +419 and +174 with t 1.98 and about 32 trades a year.

**Verdict.** All fail as implemented here.

## L0091 · Obvious levels menu (round numbers, prior day, swings)

*entry · NQ; ES · 5-min ATR brackets, 30 minutes · closed: no edge · 2026-10*

*As reported, not re-verified: 6 trades*

![One of six level trades: fade the first touch of an obvious level with a 1 ATR target and stop](../charts/L0091.svg)

**Idea.** Trade the common psychological levels six ways: fade the touch, join the break, fade a rejection, fade a failed break, join a retest, join the touch.

**Test.** 9 level families by 6 trades on NQ and ES against 20 shifted-level seeds, 1 ATR target and stop.

**Result.** 0 of 54 cells pass; ES loses in 53 of 54 cells in 2023-26. Near-miss: NQ joining a 5-minute close beyond yesterday's high or low +$11 / +$67 (t 1.99) while ES loses. The first touch of a real level carries through about $30 (NQ) and $20 (ES) more than at an arbitrary price, less than costs.

**Verdict.** No level rule pays with ATR brackets; the usable fact for discretionary trading is not to fade the first touch of a key level with a resting order.

## L0092 · Order block return-to-zone entry

*entry · NQ; ES · n/a · closed: no edge · 2026-10*

![Order block: buy the first return to the last down candle before a strong move up](../charts/L0092.svg)

**Idea.** Mark the last opposite candle before a strong move (the order block) and trade the first return to that zone.

**Test.** NQ and ES, train and test periods, against shifted zones and other candles.

**Result.** NQ -$34 and ES -$32 a trade on the test period; shifted zones and other candles do as well or better, and requiring a break of the last high does not help.

**Verdict.** As implemented here, the exact candle carries no information; do not re-test.

## L0093 · Prior-session volume-profile levels, first touch

*entry · NQ; ES · Intraday · closed: no edge · 2026-10 · bar or data study*

*As reported, not re-verified: 111 trades*

![Volume-profile levels: trade the day's first touch of a level taken from yesterday's profile](../charts/L0093.svg)

**Idea.** Trade the first touch of yesterday's value-area high and low, point of control, untested point of control, high- and low-volume nodes and prior-week levels, six trade types each.

**Test.** Session profiles built from 1-minute bars, 42 cells per market, each against 20 shifted copies under the 2023-onward standard.

**Result.** NQ 1 of 42 cells passes and ES 0 of 42, where 2 to 3 would pass by luck. The lone pass, a prior-day low-volume-node retest, has 111 trades and is negative on ES.

**Verdict.** A profile level behaves like a nearby random price.

## L0094 · VWAP anchored at 5-minute key bars

*entry · NQ; ES · 5-min · closed: no edge · 2026-10*

![Anchored VWAP: buy the first bounce off a line anchored at a key bar](../charts/L0094.svg)

**Idea.** Anchor a volume-weighted average price at each 5-minute key bar and buy the first bounce off it or fade the recovery to it.

**Test.** Tick tape with train and test periods, against the bar's midpoint, a randomly anchored VWAP and the session VWAP.

**Result.** Location against the anchored line predicts nothing stable (the spread flips from train to test). Buying the first bounce: NQ -$16, ES -$24 a contract; fading the recovery: NQ -$32, ES -$28.

**Verdict.** Null; no better than a random anchor.

## L0095 · Value migration at 11:00, long NQ

*entry · NQ · Day hold from 11:00 · closed: one market regime only · 2026-10 · bar or data study*

![Value migration: buy at 11:00 when the day's value area has moved higher, hold to the close](../charts/L0095.svg)

**Idea.** Go long NQ at 11:00 when the day's value area has migrated higher, and hold to the close.

**Test.** Bar study by period with neighbours and a random-day control.

**Result.** +$124, +$437 and +$218 a trade by period, t 2.21, 3 of 4 neighbours positive, but the random-day control matches it on 14 of 20 seeds in 2025-26.

**Verdict.** Long to the close from 11:00 was good on any day in 2025-26; closed.

## L0096 · Zone entries on correctly back-adjusted wick-cluster zones

*entry · NQ; ES · 2-min and 3-min · closed: no edge · 2026-10 · replay engine*

![One of the zone entries: buy a breakout through a zone built from clustered old wick tips](../charts/L0096.svg)

**Idea.** The author's theory was right: the earlier zone rebuilds used unadjusted contracts, so old wick tips never clustered. Rebuild the zones in the back-adjusted frame and rerun every zone entry: breakout, key-bar pullback and wick, wick test and retest, level retest, with daily-tier variants.

**Zones.** Higher-timeframe zones, two kinds: narrow price bands where the wicks of several earlier hourly candles ended at about the same price, and wider bands built the same way from daily highs and lows. [How zones are built](../zones.md)

**Test.** Corrected generator validated against the chart indicator, then 38 replay arms (19 zone configs, real and shifted) on 2019-10 to 2026-08, with 20 seeded shifted controls as a follow-up.

**Result.** All 13 zone entries are negative or flat on NQ and ES; the best cell, an ES zone breakout, makes +$11.8 a trade with day-t 1.0. Real zones beat the seeded controls in 14, 10, 3 and 20 of 20 across four cells and the real arm loses in three of them. Another trader's zone files are a different object and trade no better.

**Verdict.** The zone family is closed on the corrected zones as well.

**Replay runs.** Every replay-engine run tied to this idea, computed for this edition: one contract a trade, after $3.98 a round trip, whole trade list. "Windows" is the number of contract periods in the list. See the README for the definitions. The viewer (`index.html`) shows a board and an equity curve for each row.

| Run | Market | Windows | Trades | Wins | Net P&L | $ a trade | Profit factor | Sharpe | Max drawdown | Avg win | Avg loss | Largest win | Largest loss | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Key-bar level retest with daily-tier zones, 3-minute bars, corrected zones | NQ | 28 | 11,169 | 18 % | -$107,663 | -$10 | 0.92 | -0.87 | -$117,668 | +$616 | -$149 | +$14,996 | -$2,884 | -2.34 |
| Key-bar level retest with daily-tier zones, 3-minute bars, corrected zones | ES | 28 | 9,954 | 21 % | -$87,154 | -$9 | 0.90 | -1.21 | -$100,834 | +$358 | -$108 | +$5,109 | -$1,754 | -3.30 |
| Key-bar level retest, 3-minute bars, corrected zones | NQ | 28 | 11,167 | 18 % | -$107,550 | -$10 | 0.92 | -0.87 | -$117,555 | +$616 | -$149 | +$14,996 | -$2,884 | -2.34 |
| Key-bar level retest, 3-minute bars, corrected zones | ES | 28 | 9,951 | 21 % | -$87,330 | -$9 | 0.90 | -1.21 | -$101,076 | +$358 | -$108 | +$5,109 | -$1,754 | -3.31 |
| Key-bar pullback at a zone, 2-minute bars, another trader's full zone file | NQ | 11 | 206 | 50 % | -$1,485 | -$7 | 0.97 | -0.14 | -$7,134 | +$419 | -$425 | +$1,641 | -$1,459 | -0.17 |
| Key-bar pullback at a zone, 2-minute bars, another trader's full zone file | ES | 11 | 121 | 57 % | +$4,556 | +$38 | 1.30 | 0.91 | -$4,023 | +$288 | -$294 | +$996 | -$1,229 | +1.16 |
| Key-bar pullback at a zone, 2-minute bars, another trader's zones only | NQ | 11 | 168 | 52 % | +$2,611 | +$16 | 1.07 | 0.26 | -$4,837 | +$432 | -$431 | +$1,641 | -$1,459 | +0.32 |
| Key-bar pullback at a zone, 2-minute bars, another trader's zones only | ES | 11 | 93 | 55 % | +$2,555 | +$27 | 1.19 | 0.54 | -$3,819 | +$309 | -$314 | +$996 | -$1,229 | +0.67 |
| Key-bar pullback at a zone, 2-minute bars, corrected zones | NQ | 28 | 1,319 | 48 % | -$31,690 | -$24 | 0.88 | -0.70 | -$38,310 | +$382 | -$400 | +$1,561 | -$1,909 | -1.88 |
| Key-bar pullback at a zone, 2-minute bars, corrected zones | ES | 28 | 657 | 50 % | -$2,415 | -$4 | 0.97 | -0.11 | -$16,103 | +$274 | -$287 | +$1,571 | -$1,229 | -0.29 |
| Key-bar pullback at a zone, 3-minute bars, another trader's full zone file | NQ | 11 | 215 | 50 % | -$1,406 | -$7 | 0.97 | -0.15 | -$12,136 | +$447 | -$465 | +$1,831 | -$1,494 | -0.19 |
| Key-bar pullback at a zone, 3-minute bars, another trader's full zone file | ES | 11 | 127 | 52 % | +$5,145 | +$41 | 1.33 | 1.12 | -$3,338 | +$311 | -$252 | +$1,034 | -$516 | +1.37 |
| Key-bar pullback at a zone, 3-minute bars, another trader's zones only | NQ | 11 | 176 | 50 % | -$4,215 | -$24 | 0.90 | -0.48 | -$12,621 | +$446 | -$494 | +$1,831 | -$1,494 | -0.59 |
| Key-bar pullback at a zone, 3-minute bars, another trader's zones only | ES | 11 | 90 | 53 % | +$3,492 | +$39 | 1.31 | 0.96 | -$2,603 | +$308 | -$269 | +$946 | -$516 | +1.16 |
| Key-bar pullback at a zone, 3-minute bars, corrected zones | NQ | 28 | 1,164 | 48 % | +$5,502 | +$5 | 1.02 | 0.11 | -$30,067 | +$481 | -$436 | +$3,411 | -$5,529 | +0.29 |
| Key-bar pullback at a zone, 3-minute bars, corrected zones | ES | 28 | 652 | 49 % | -$19,282 | -$30 | 0.83 | -0.67 | -$21,252 | +$300 | -$348 | +$1,571 | -$1,591 | -1.81 |
| Key-bar wick at a zone, 2-minute bars, another trader's full zone file | NQ | 11 | 628 | 44 % | -$21,514 | -$34 | 0.78 | -1.82 | -$24,134 | +$271 | -$272 | +$1,641 | -$1,459 | -2.26 |
| Key-bar wick at a zone, 2-minute bars, another trader's full zone file | ES | 11 | 453 | 50 % | +$385 | +$1 | 1.01 | 0.07 | -$5,375 | +$186 | -$187 | +$946 | -$1,229 | +0.09 |
| Key-bar wick at a zone, 2-minute bars, another trader's zones only | NQ | 11 | 626 | 44 % | -$21,091 | -$34 | 0.78 | -1.79 | -$23,711 | +$271 | -$273 | +$1,641 | -$1,459 | -2.21 |
| Key-bar wick at a zone, 2-minute bars, another trader's zones only | ES | 11 | 442 | 51 % | +$1,016 | +$2 | 1.02 | 0.19 | -$5,067 | +$185 | -$188 | +$946 | -$1,229 | +0.23 |
| Key-bar wick at a zone, 2-minute bars, corrected zones | NQ | 28 | 1,739 | 48 % | -$11,221 | -$6 | 0.95 | -0.33 | -$18,394 | +$249 | -$247 | +$1,431 | -$1,909 | -0.87 |
| Key-bar wick at a zone, 2-minute bars, corrected zones | ES | 28 | 1,585 | 49 % | -$17,433 | -$11 | 0.88 | -0.81 | -$23,568 | +$167 | -$181 | +$946 | -$916 | -2.16 |
| Key-bar wick at a zone, 3-minute bars, corrected zones | NQ | 28 | 1,222 | 46 % | -$3,869 | -$3 | 0.98 | -0.11 | -$15,534 | +$323 | -$283 | +$1,846 | -$1,729 | -0.29 |
| Key-bar wick at a zone, 3-minute bars, corrected zones | ES | 28 | 1,163 | 48 % | -$21,279 | -$18 | 0.83 | -0.97 | -$25,369 | +$192 | -$212 | +$809 | -$1,591 | -2.61 |
| Wick retest of a zone, 2-minute bars, corrected zones | NQ | 28 | 1,461 | 49 % | -$49,655 | -$34 | 0.85 | -0.94 | -$53,452 | +$393 | -$447 | +$2,166 | -$2,839 | -2.51 |
| Wick retest of a zone, 2-minute bars, corrected zones | ES | 28 | 823 | 54 % | -$4,901 | -$6 | 0.96 | -0.18 | -$20,982 | +$272 | -$325 | +$1,571 | -$2,716 | -0.47 |
| Wick test of a zone, 2-minute bars, corrected zones | NQ | 28 | 4,581 | 46 % | -$29,532 | -$6 | 0.95 | -0.55 | -$48,509 | +$246 | -$226 | +$1,846 | -$739 | -1.48 |
| Wick test of a zone, 2-minute bars, corrected zones | ES | 28 | 3,981 | 52 % | -$40,982 | -$10 | 0.88 | -1.19 | -$42,337 | +$143 | -$178 | +$2,821 | -$1,216 | -3.20 |
| Wick test with daily-tier zones, 2-minute bars, corrected zones | NQ | 28 | 4,840 | 46 % | -$39,638 | -$8 | 0.93 | -0.74 | -$48,791 | +$244 | -$225 | +$1,846 | -$739 | -1.97 |
| Wick test with daily-tier zones, 2-minute bars, corrected zones | ES | 28 | 4,240 | 52 % | -$46,875 | -$11 | 0.87 | -1.33 | -$49,256 | +$141 | -$176 | +$2,821 | -$1,216 | -3.57 |
| Zone breakout with daily-tier zones, 2-minute bars, corrected zones | NQ | 28 | 1,288 | 34 % | -$10,961 | -$9 | 0.94 | -0.31 | -$14,320 | +$421 | -$235 | +$1,546 | -$1,089 | -0.84 |
| Zone breakout with daily-tier zones, 2-minute bars, corrected zones | ES | 28 | 653 | 36 % | +$1,251 | +$2 | 1.02 | 0.07 | -$7,943 | +$299 | -$162 | +$2,821 | -$779 | +0.18 |
| Zone breakout with daily-tier zones, 3-minute bars, corrected zones | NQ | 28 | 1,288 | 35 % | -$2,576 | -$2 | 0.99 | -0.06 | -$14,040 | +$481 | -$265 | +$1,846 | -$1,809 | -0.17 |
| Zone breakout with daily-tier zones, 3-minute bars, corrected zones | ES | 28 | 662 | 37 % | +$1,078 | +$2 | 1.01 | 0.05 | -$7,267 | +$324 | -$185 | +$2,821 | -$1,566 | +0.13 |
| Zone breakout, 2-minute bars, another trader's full zone file | NQ | 11 | 187 | 30 % | -$8,219 | -$44 | 0.75 | -1.34 | -$10,354 | +$439 | -$256 | +$1,396 | -$684 | -1.64 |
| Zone breakout, 2-minute bars, another trader's full zone file | ES | 11 | 157 | 36 % | -$3,112 | -$20 | 0.81 | -0.85 | -$4,693 | +$235 | -$165 | +$909 | -$779 | -1.04 |
| Zone breakout, 2-minute bars, another trader's zones only | NQ | 11 | 106 | 36 % | -$1,892 | -$18 | 0.90 | -0.36 | -$3,539 | +$468 | -$289 | +$1,396 | -$684 | -0.45 |
| Zone breakout, 2-minute bars, another trader's zones only | ES | 11 | 103 | 37 % | -$2,522 | -$24 | 0.80 | -0.78 | -$3,684 | +$258 | -$190 | +$909 | -$779 | -0.95 |
| Zone breakout, 2-minute bars, corrected zones | NQ | 28 | 1,545 | 34 % | -$14,069 | -$9 | 0.94 | -0.35 | -$19,507 | +$424 | -$235 | +$1,571 | -$1,089 | -0.94 |
| Zone breakout, 2-minute bars, corrected zones | ES | 28 | 774 | 34 % | -$4,806 | -$6 | 0.94 | -0.25 | -$11,325 | +$298 | -$159 | +$2,821 | -$766 | -0.66 |
| Zone breakout, 3-minute bars, another trader's full zone file | NQ | 11 | 188 | 32 % | -$12,733 | -$68 | 0.69 | -1.57 | -$15,556 | +$461 | -$321 | +$966 | -$1,949 | -1.95 |
| Zone breakout, 3-minute bars, another trader's full zone file | ES | 11 | 158 | 34 % | -$1,766 | -$11 | 0.90 | -0.43 | -$3,666 | +$288 | -$162 | +$1,034 | -$1,554 | -0.54 |
| Zone breakout, 3-minute bars, another trader's zones only | NQ | 11 | 134 | 35 % | -$10,728 | -$80 | 0.67 | -1.46 | -$13,747 | +$465 | -$374 | +$966 | -$1,949 | -1.82 |
| Zone breakout, 3-minute bars, another trader's zones only | ES | 11 | 102 | 38 % | -$618 | -$6 | 0.95 | -0.18 | -$2,182 | +$285 | -$186 | +$946 | -$1,554 | -0.22 |
| Zone breakout, 3-minute bars, corrected zones | NQ | 28 | 1,546 | 34 % | -$2,808 | -$2 | 0.99 | -0.07 | -$22,768 | +$484 | -$258 | +$1,846 | -$1,254 | -0.17 |
| Zone breakout, 3-minute bars, corrected zones | ES | 28 | 783 | 37 % | +$8,584 | +$11 | 1.10 | 0.36 | -$5,410 | +$328 | -$179 | +$2,821 | -$729 | +0.96 |
| Key-bar level retest with daily-tier zones, 3-minute bars, shifted control zones (control) | NQ | 28 | 11,174 | 18 % | -$106,833 | -$10 | 0.92 | -0.86 | -$115,073 | +$618 | -$149 | +$14,996 | -$2,884 | -2.33 |
| Key-bar level retest with daily-tier zones, 3-minute bars, shifted control zones (control) | ES | 28 | 9,954 | 21 % | -$82,092 | -$8 | 0.90 | -1.14 | -$95,773 | +$357 | -$108 | +$5,109 | -$1,754 | -3.10 |
| Key-bar level retest, 3-minute bars, shifted control zones (control) | NQ | 28 | 11,167 | 18 % | -$106,855 | -$10 | 0.92 | -0.86 | -$115,095 | +$618 | -$149 | +$14,996 | -$2,884 | -2.33 |
| Key-bar level retest, 3-minute bars, shifted control zones (control) | ES | 28 | 9,951 | 21 % | -$81,917 | -$8 | 0.90 | -1.14 | -$95,756 | +$357 | -$108 | +$5,109 | -$1,754 | -3.10 |
| Key-bar pullback at a zone, 2-minute bars, shifted control zones (control) | NQ | 28 | 1,350 | 48 % | -$37,738 | -$28 | 0.87 | -0.79 | -$44,981 | +$382 | -$407 | +$1,776 | -$1,909 | -2.12 |
| Key-bar pullback at a zone, 2-minute bars, shifted control zones (control) | ES | 28 | 637 | 51 % | -$6,935 | -$11 | 0.93 | -0.31 | -$12,387 | +$268 | -$297 | +$1,571 | -$1,054 | -0.83 |
| Key-bar pullback at a zone, 3-minute bars, shifted control zones (control) | NQ | 28 | 1,279 | 50 % | +$19,415 | +$15 | 1.07 | 0.35 | -$23,793 | +$475 | -$440 | +$3,411 | -$5,529 | +0.94 |
| Key-bar pullback at a zone, 3-minute bars, shifted control zones (control) | ES | 28 | 653 | 50 % | -$13,174 | -$20 | 0.88 | -0.53 | -$17,704 | +$296 | -$330 | +$1,571 | -$1,191 | -1.41 |
| Key-bar wick at a zone, 2-minute bars, shifted control zones (control) | NQ | 28 | 1,727 | 44 % | -$47,963 | -$28 | 0.80 | -1.36 | -$50,937 | +$245 | -$245 | +$1,531 | -$1,534 | -3.65 |
| Key-bar wick at a zone, 2-minute bars, shifted control zones (control) | ES | 28 | 1,531 | 50 % | -$6,118 | -$4 | 0.95 | -0.28 | -$15,106 | +$170 | -$177 | +$1,159 | -$1,004 | -0.74 |
| Key-bar wick at a zone, 3-minute bars, shifted control zones (control) | NQ | 28 | 1,293 | 46 % | -$1,151 | -$1 | 0.99 | -0.03 | -$20,541 | +$318 | -$278 | +$3,411 | -$1,819 | -0.08 |
| Key-bar wick at a zone, 3-minute bars, shifted control zones (control) | ES | 28 | 1,269 | 50 % | -$14,063 | -$11 | 0.89 | -0.64 | -$17,948 | +$184 | -$207 | +$884 | -$941 | -1.72 |
| Wick retest of a zone, 2-minute bars, shifted control zones (control) | NQ | 28 | 1,426 | 50 % | -$37,625 | -$26 | 0.88 | -0.72 | -$46,632 | +$401 | -$445 | +$2,166 | -$2,749 | -1.92 |
| Wick retest of a zone, 2-minute bars, shifted control zones (control) | ES | 28 | 817 | 54 % | -$13,064 | -$16 | 0.90 | -0.50 | -$19,544 | +$259 | -$335 | +$1,571 | -$2,716 | -1.33 |
| Wick test of a zone, 2-minute bars, shifted control zones (control) | NQ | 28 | 4,561 | 46 % | -$16,958 | -$4 | 0.97 | -0.34 | -$29,967 | +$245 | -$219 | +$2,091 | -$1,344 | -0.90 |
| Wick test of a zone, 2-minute bars, shifted control zones (control) | ES | 28 | 4,131 | 53 % | -$34,091 | -$8 | 0.90 | -1.06 | -$38,683 | +$136 | -$171 | +$2,821 | -$1,391 | -2.84 |
| Wick test with daily-tier zones, 2-minute bars, shifted control zones (control) | NQ | 28 | 4,883 | 47 % | +$41 | $0 | 1.00 | 0.00 | -$19,492 | +$247 | -$218 | +$2,091 | -$1,344 | +0.00 |
| Wick test with daily-tier zones, 2-minute bars, shifted control zones (control) | ES | 28 | 4,458 | 53 % | -$35,393 | -$8 | 0.90 | -1.08 | -$40,953 | +$134 | -$170 | +$2,821 | -$1,391 | -2.90 |
| Zone breakout with daily-tier zones, 2-minute bars, shifted control zones (control) | NQ | 28 | 1,360 | 32 % | -$24,893 | -$18 | 0.89 | -0.68 | -$45,729 | +$454 | -$238 | +$1,896 | -$1,114 | -1.82 |
| Zone breakout with daily-tier zones, 2-minute bars, shifted control zones (control) | ES | 28 | 623 | 34 % | -$13,667 | -$22 | 0.80 | -0.75 | -$17,708 | +$267 | -$168 | +$2,821 | -$816 | -2.02 |
| Zone breakout with daily-tier zones, 3-minute bars, shifted control zones (control) | NQ | 28 | 1,291 | 35 % | +$4,452 | +$3 | 1.02 | 0.11 | -$12,542 | +$503 | -$269 | +$3,411 | -$1,979 | +0.29 |
| Zone breakout with daily-tier zones, 3-minute bars, shifted control zones (control) | ES | 28 | 639 | 32 % | -$8,493 | -$13 | 0.89 | -0.45 | -$13,068 | +$341 | -$178 | +$2,821 | -$1,566 | -1.21 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 1 (control) | NQ | 28 | 1,218 | 31 % | -$25,023 | -$21 | 0.87 | -0.75 | -$30,476 | +$453 | -$231 | +$1,771 | -$1,079 | -2.01 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 1 (control) | ES | 28 | 564 | 34 % | -$2,932 | -$5 | 0.95 | -0.17 | -$10,961 | +$296 | -$161 | +$2,821 | -$741 | -0.46 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 10 (control) | NQ | 28 | 1,271 | 31 % | -$30,009 | -$24 | 0.85 | -0.84 | -$42,667 | +$455 | -$235 | +$1,871 | -$1,019 | -2.25 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 10 (control) | ES | 28 | 597 | 33 % | -$4,201 | -$7 | 0.93 | -0.24 | -$10,545 | +$307 | -$159 | +$2,821 | -$466 | -0.65 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 11 (control) | NQ | 28 | 1,288 | 33 % | -$24,991 | -$19 | 0.88 | -0.72 | -$34,787 | +$433 | -$239 | +$1,751 | -$1,054 | -1.93 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 11 (control) | ES | 28 | 591 | 35 % | -$1,065 | -$2 | 0.98 | -0.06 | -$11,711 | +$294 | -$161 | +$2,821 | -$491 | -0.16 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 12 (control) | NQ | 28 | 1,230 | 31 % | -$27,535 | -$22 | 0.86 | -0.80 | -$33,759 | +$449 | -$235 | +$1,756 | -$1,094 | -2.13 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 12 (control) | ES | 28 | 586 | 32 % | -$13,807 | -$24 | 0.79 | -0.81 | -$16,691 | +$276 | -$162 | +$2,821 | -$766 | -2.17 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 13 (control) | NQ | 28 | 1,314 | 34 % | -$3,090 | -$2 | 0.98 | -0.09 | -$23,267 | +$454 | -$237 | +$1,876 | -$1,104 | -0.23 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 13 (control) | ES | 28 | 598 | 33 % | -$7,443 | -$12 | 0.89 | -0.46 | -$14,162 | +$303 | -$167 | +$1,609 | -$816 | -1.21 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 14 (control) | NQ | 28 | 1,288 | 31 % | -$21,181 | -$16 | 0.90 | -0.55 | -$29,395 | +$460 | -$233 | +$1,896 | -$1,084 | -1.48 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 14 (control) | ES | 28 | 605 | 35 % | -$3,295 | -$5 | 0.95 | -0.17 | -$14,003 | +$286 | -$165 | +$2,821 | -$779 | -0.45 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 15 (control) | NQ | 28 | 1,215 | 34 % | +$8,879 | +$7 | 1.05 | 0.24 | -$13,460 | +$467 | -$229 | +$2,256 | -$1,054 | +0.65 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 15 (control) | ES | 28 | 630 | 35 % | +$480 | +$1 | 1.01 | 0.03 | -$8,190 | +$289 | -$157 | +$2,821 | -$491 | +0.07 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 16 (control) | NQ | 28 | 1,257 | 31 % | -$26,178 | -$21 | 0.87 | -0.69 | -$39,369 | +$460 | -$240 | +$1,626 | -$1,084 | -1.86 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 16 (control) | ES | 28 | 592 | 38 % | +$4,044 | +$7 | 1.07 | 0.23 | -$7,600 | +$284 | -$163 | +$2,821 | -$791 | +0.61 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 17 (control) | NQ | 28 | 1,216 | 34 % | -$12,620 | -$10 | 0.93 | -0.37 | -$21,551 | +$430 | -$238 | +$1,896 | -$1,099 | -0.97 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 17 (control) | ES | 28 | 612 | 32 % | -$6,398 | -$10 | 0.90 | -0.37 | -$12,951 | +$290 | -$155 | +$2,821 | -$791 | -0.99 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 18 (control) | NQ | 28 | 1,239 | 31 % | -$25,866 | -$21 | 0.87 | -0.75 | -$32,039 | +$452 | -$235 | +$1,631 | -$1,059 | -2.02 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 18 (control) | ES | 28 | 606 | 37 % | +$2,976 | +$5 | 1.05 | 0.16 | -$7,036 | +$294 | -$163 | +$2,821 | -$766 | +0.44 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 19 (control) | NQ | 28 | 1,239 | 32 % | -$9,556 | -$8 | 0.95 | -0.26 | -$23,241 | +$463 | -$233 | +$1,976 | -$1,054 | -0.71 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 19 (control) | ES | 28 | 590 | 34 % | -$3,561 | -$6 | 0.94 | -0.21 | -$7,147 | +$296 | -$163 | +$2,821 | -$766 | -0.55 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 2 (control) | NQ | 28 | 1,227 | 31 % | -$19,123 | -$16 | 0.90 | -0.53 | -$25,632 | +$468 | -$237 | +$1,891 | -$1,114 | -1.40 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 2 (control) | ES | 28 | 616 | 35 % | -$6,627 | -$11 | 0.90 | -0.39 | -$9,706 | +$269 | -$160 | +$2,821 | -$766 | -1.04 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 20 (control) | NQ | 28 | 1,275 | 31 % | -$23,065 | -$18 | 0.89 | -0.66 | -$33,558 | +$462 | -$232 | +$1,861 | -$1,089 | -1.76 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 20 (control) | ES | 28 | 583 | 37 % | +$1,167 | +$2 | 1.02 | 0.07 | -$7,541 | +$280 | -$163 | +$1,571 | -$816 | +0.19 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 3 (control) | NQ | 28 | 1,281 | 31 % | -$22,183 | -$17 | 0.89 | -0.63 | -$30,668 | +$459 | -$231 | +$2,156 | -$1,054 | -1.67 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 3 (control) | ES | 28 | 586 | 34 % | -$4,045 | -$7 | 0.93 | -0.23 | -$6,583 | +$288 | -$157 | +$2,821 | -$466 | -0.62 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 4 (control) | NQ | 28 | 1,250 | 34 % | -$415 | $0 | 1.00 | -0.01 | -$20,167 | +$456 | -$235 | +$2,326 | -$1,119 | -0.03 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 4 (control) | ES | 28 | 578 | 34 % | -$3,488 | -$6 | 0.94 | -0.21 | -$7,489 | +$283 | -$157 | +$2,821 | -$516 | -0.57 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 5 (control) | NQ | 28 | 1,250 | 31 % | -$22,835 | -$18 | 0.89 | -0.62 | -$36,517 | +$459 | -$236 | +$1,896 | -$1,089 | -1.66 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 5 (control) | ES | 28 | 571 | 32 % | -$12,735 | -$22 | 0.80 | -0.74 | -$20,713 | +$289 | -$165 | +$2,821 | -$791 | -1.99 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 6 (control) | NQ | 28 | 1,250 | 35 % | +$1,425 | +$1 | 1.01 | 0.04 | -$16,530 | +$441 | -$231 | +$1,871 | -$1,054 | +0.11 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 6 (control) | ES | 28 | 613 | 34 % | -$490 | -$1 | 0.99 | -0.03 | -$8,428 | +$301 | -$157 | +$2,821 | -$779 | -0.07 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 7 (control) | NQ | 28 | 1,247 | 31 % | -$29,068 | -$23 | 0.86 | -0.78 | -$38,562 | +$455 | -$239 | +$1,921 | -$1,069 | -2.10 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 7 (control) | ES | 28 | 595 | 33 % | -$12,256 | -$21 | 0.81 | -0.72 | -$15,937 | +$269 | -$162 | +$2,821 | -$816 | -1.93 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 8 (control) | NQ | 28 | 1,241 | 31 % | -$29,619 | -$24 | 0.85 | -0.86 | -$38,669 | +$438 | -$235 | +$1,896 | -$1,054 | -2.31 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 8 (control) | ES | 28 | 560 | 34 % | -$5,691 | -$10 | 0.90 | -0.34 | -$12,509 | +$286 | -$161 | +$2,821 | -$779 | -0.90 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 9 (control) | NQ | 28 | 1,240 | 33 % | -$7,105 | -$6 | 0.96 | -0.21 | -$22,475 | +$453 | -$235 | +$1,896 | -$1,084 | -0.56 |
| Zone breakout, 2-minute bars, randomly shifted zones, seed 9 (control) | ES | 28 | 599 | 34 % | -$7,672 | -$13 | 0.88 | -0.44 | -$12,126 | +$284 | -$166 | +$2,821 | -$766 | -1.16 |
| Zone breakout, 2-minute bars, shifted control zones (control) | NQ | 28 | 1,586 | 31 % | -$40,507 | -$26 | 0.84 | -1.06 | -$53,562 | +$445 | -$237 | +$1,896 | -$1,094 | -2.84 |
| Zone breakout, 2-minute bars, shifted control zones (control) | ES | 28 | 705 | 33 % | -$13,856 | -$20 | 0.82 | -0.72 | -$18,282 | +$271 | -$164 | +$2,821 | -$816 | -1.93 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 1 (control) | NQ | 28 | 1,221 | 34 % | +$13,645 | +$11 | 1.07 | 0.32 | -$12,362 | +$523 | -$258 | +$3,411 | -$1,244 | +0.86 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 1 (control) | ES | 28 | 606 | 31 % | -$10,887 | -$18 | 0.85 | -0.57 | -$17,936 | +$322 | -$172 | +$2,821 | -$866 | -1.52 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 10 (control) | NQ | 28 | 1,227 | 35 % | +$15,297 | +$12 | 1.07 | 0.39 | -$15,480 | +$520 | -$263 | +$3,411 | -$1,259 | +1.04 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 10 (control) | ES | 28 | 635 | 33 % | -$2,227 | -$4 | 0.97 | -0.12 | -$6,460 | +$335 | -$168 | +$2,821 | -$604 | -0.31 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 11 (control) | NQ | 28 | 1,247 | 33 % | -$4,863 | -$4 | 0.98 | -0.12 | -$20,410 | +$524 | -$264 | +$3,411 | -$1,329 | -0.31 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 11 (control) | ES | 28 | 664 | 31 % | -$6,880 | -$10 | 0.91 | -0.36 | -$7,291 | +$345 | -$173 | +$2,821 | -$504 | -0.97 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 12 (control) | NQ | 28 | 1,206 | 34 % | +$8,145 | +$7 | 1.04 | 0.19 | -$13,651 | +$522 | -$264 | +$3,411 | -$1,359 | +0.50 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 12 (control) | ES | 28 | 623 | 32 % | -$12,442 | -$20 | 0.83 | -0.66 | -$14,616 | +$314 | -$178 | +$2,821 | -$904 | -1.76 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 13 (control) | NQ | 28 | 1,249 | 33 % | +$124 | $0 | 1.00 | 0.00 | -$15,811 | +$524 | -$261 | +$3,411 | -$1,384 | +0.01 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 13 (control) | ES | 28 | 626 | 31 % | -$12,991 | -$21 | 0.82 | -0.74 | -$14,131 | +$312 | -$173 | +$1,571 | -$904 | -1.97 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 14 (control) | NQ | 28 | 1,264 | 34 % | +$1,154 | +$1 | 1.01 | 0.03 | -$17,879 | +$515 | -$261 | +$3,411 | -$1,284 | +0.07 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 14 (control) | ES | 28 | 639 | 34 % | -$143 | $0 | 1.00 | -0.01 | -$6,661 | +$340 | -$175 | +$2,821 | -$804 | -0.02 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 15 (control) | NQ | 28 | 1,189 | 34 % | +$13,653 | +$11 | 1.07 | 0.33 | -$15,621 | +$534 | -$256 | +$3,411 | -$1,154 | +0.89 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 15 (control) | ES | 28 | 636 | 35 % | +$2,394 | +$4 | 1.03 | 0.12 | -$7,378 | +$326 | -$167 | +$2,821 | -$904 | +0.33 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 16 (control) | NQ | 28 | 1,198 | 34 % | +$9,932 | +$8 | 1.05 | 0.24 | -$13,126 | +$555 | -$268 | +$3,411 | -$1,339 | +0.64 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 16 (control) | ES | 28 | 643 | 35 % | +$5,491 | +$9 | 1.08 | 0.28 | -$5,521 | +$348 | -$175 | +$2,821 | -$916 | +0.74 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 17 (control) | NQ | 28 | 1,229 | 34 % | +$2,834 | +$2 | 1.01 | 0.07 | -$12,942 | +$524 | -$266 | +$3,411 | -$1,289 | +0.18 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 17 (control) | ES | 28 | 621 | 30 % | -$17,109 | -$28 | 0.77 | -0.99 | -$19,241 | +$319 | -$172 | +$2,821 | -$916 | -2.68 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 18 (control) | NQ | 28 | 1,255 | 35 % | +$18,470 | +$15 | 1.09 | 0.41 | -$15,880 | +$529 | -$266 | +$3,411 | -$1,389 | +1.11 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 18 (control) | ES | 28 | 615 | 35 % | +$1,202 | +$2 | 1.02 | 0.06 | -$8,854 | +$328 | -$173 | +$2,821 | -$779 | +0.16 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 19 (control) | NQ | 28 | 1,214 | 35 % | +$5,693 | +$5 | 1.03 | 0.14 | -$19,485 | +$503 | -$263 | +$3,411 | -$1,354 | +0.38 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 19 (control) | ES | 28 | 639 | 32 % | -$8,193 | -$13 | 0.89 | -0.43 | -$9,574 | +$318 | -$169 | +$2,821 | -$904 | -1.16 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 2 (control) | NQ | 28 | 1,269 | 35 % | +$24,609 | +$19 | 1.11 | 0.55 | -$15,484 | +$544 | -$266 | +$3,411 | -$1,359 | +1.47 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 2 (control) | ES | 28 | 641 | 32 % | -$2,939 | -$5 | 0.96 | -0.14 | -$10,977 | +$349 | -$172 | +$2,821 | -$916 | -0.38 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 20 (control) | NQ | 28 | 1,247 | 34 % | +$4,337 | +$3 | 1.02 | 0.11 | -$18,486 | +$517 | -$265 | +$3,411 | -$1,269 | +0.28 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 20 (control) | ES | 28 | 672 | 33 % | -$9,725 | -$14 | 0.88 | -0.55 | -$11,044 | +$318 | -$175 | +$1,571 | -$716 | -1.45 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 3 (control) | NQ | 28 | 1,278 | 33 % | -$5,196 | -$4 | 0.98 | -0.13 | -$19,663 | +$509 | -$258 | +$3,411 | -$1,304 | -0.34 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 3 (control) | ES | 28 | 622 | 30 % | -$14,476 | -$23 | 0.81 | -0.80 | -$14,684 | +$331 | -$177 | +$2,821 | -$666 | -2.12 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 4 (control) | NQ | 28 | 1,154 | 34 % | +$7,732 | +$7 | 1.04 | 0.20 | -$13,214 | +$530 | -$265 | +$3,411 | -$1,374 | +0.53 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 4 (control) | ES | 28 | 605 | 32 % | -$8,920 | -$15 | 0.88 | -0.48 | -$11,055 | +$332 | -$176 | +$2,821 | -$554 | -1.29 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 5 (control) | NQ | 28 | 1,246 | 35 % | +$35,666 | +$29 | 1.18 | 0.79 | -$17,378 | +$541 | -$252 | +$3,411 | -$1,134 | +2.12 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 5 (control) | ES | 28 | 671 | 31 % | -$14,883 | -$22 | 0.82 | -0.75 | -$21,647 | +$322 | -$175 | +$2,821 | -$916 | -1.99 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 6 (control) | NQ | 28 | 1,231 | 35 % | +$12,111 | +$10 | 1.06 | 0.30 | -$14,664 | +$513 | -$257 | +$3,411 | -$1,259 | +0.80 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 6 (control) | ES | 28 | 624 | 30 % | -$14,884 | -$24 | 0.81 | -0.84 | -$15,857 | +$336 | -$174 | +$2,821 | -$916 | -2.26 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 7 (control) | NQ | 28 | 1,200 | 33 % | -$6,621 | -$6 | 0.97 | -0.16 | -$20,590 | +$541 | -$270 | +$3,411 | -$1,374 | -0.44 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 7 (control) | ES | 28 | 647 | 34 % | -$3,625 | -$6 | 0.95 | -0.18 | -$10,975 | +$316 | -$174 | +$2,821 | -$829 | -0.48 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 8 (control) | NQ | 28 | 1,155 | 34 % | +$17,468 | +$15 | 1.09 | 0.44 | -$13,493 | +$535 | -$247 | +$3,411 | -$1,309 | +1.18 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 8 (control) | ES | 28 | 596 | 33 % | -$6,372 | -$11 | 0.91 | -0.35 | -$10,710 | +$328 | -$174 | +$2,821 | -$679 | -0.93 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 9 (control) | NQ | 28 | 1,205 | 35 % | +$18,904 | +$16 | 1.09 | 0.44 | -$13,642 | +$524 | -$263 | +$3,411 | -$1,269 | +1.19 |
| Zone breakout, 3-minute bars, randomly shifted zones, seed 9 (control) | ES | 28 | 595 | 36 % | +$2,957 | +$5 | 1.04 | 0.16 | -$8,464 | +$329 | -$179 | +$2,821 | -$604 | +0.42 |
| Zone breakout, 3-minute bars, shifted control zones (control) | NQ | 28 | 1,540 | 35 % | +$7,951 | +$5 | 1.03 | 0.17 | -$18,992 | +$503 | -$265 | +$3,411 | -$1,254 | +0.47 |
| Zone breakout, 3-minute bars, shifted control zones (control) | ES | 28 | 757 | 32 % | -$10,900 | -$14 | 0.88 | -0.56 | -$15,152 | +$326 | -$174 | +$2,821 | -$916 | -1.51 |


## L0097 · 15-minute level tags as size dials on automated strategies

*sizing · NQ · 15-min levels · closed: no edge · 2026-11*

**Idea.** Turn two observations from discretionary trading into size dials on ten automated strategies: reduce size when a 15-minute moving-average level lies between entry and one ATR ahead, or when that level was traded in the last 60 minutes.

**Test.** Pre-stated: predicted sign in three eras and at least 19 of 20 random subsets, 18 cells.

**Result.** 0 of 18 pass. Post hoc, trend strategies do better with a level in the way and fades do worse.

**Verdict.** The levels are a filter for discretionary trading, not a dial for a bot.

## L0098 · Anchored VWAP as a magnet or support / resistance

*study · NQ; ES · 15-min, 60-min, daily anchors · closed: no edge · 2026-11*

![Anchored VWAP: a volume-weighted average started at a pivot low, expected to pull price back and hold it](../charts/L0098.svg)

**Idea.** Anchor a volume-weighted average price at pivot highs and lows, 5-minute spike bars or high-volume bars, and expect price to be pulled to it or to hold at it.

**Test.** NQ and ES 2018 to 2026, pre-registered, against anchored VWAPs from random anchors (20 seeds), both halves.

**Result.** 0 of 12 lines beat 19 of 20 random-anchor seeds. Drift toward the line about zero, first touch a coin flip, fading the touch about $0 a contract; 98 to 100 % of lines get touched, random ones equally.

**Verdict.** 'Price returns to the anchored VWAP' is the line chasing price.

## L0099 · Band lines as a ladder of levels

*study · NQ; ES · 1-min bands · closed: no edge · 2026-11*

**Idea.** Treat the ATR band lines as rungs where swings turn, hold or break.

**Test.** Against shifted fake ladders.

**Result.** Swing extremes, hold / break, climb and pause all match the fake ladders; a scalp off a line loses about $25 to $34 a contract.

**Verdict.** Lines are not levels.

## L0100 · Band scalps at volume-profile hot spots

*entry · NQ · Tick, rolling and composite profiles · closed: no edge · 2026-11*

![Volume-node scalp: take a band scalp only when price is at a volume-profile node](../charts/L0100.svg)

**Idea.** Take band-style scalps only near volume-profile nodes: rolling 60- and 120-minute nodes, the overnight node, 5- and 20-day composites, rejection or acceptance with delta, a low-volume node ahead, and a value-width switch (seven ideas).

**Test.** NQ ticks 2023-01 to 2026-10 with a 0.7 ATR target and 1 ATR stop, against shifted-node controls.

**Result.** 0 of 32 cell-and-exit combinations pass; the best is about -$12 a trade against a baseline fade of -$13.8. Real nodes do no better than shifted nodes.

**Verdict.** Volume-profile nodes add nothing to band entries.

## L0101 · Gap-up fade and overnight aggressor flow

*entry · NQ; ES · Daily · closed: no edge · 2026-11*

![Gap-up fade: sell short at the open when the market opens above the prior close](../charts/L0101.svg)

**Idea.** Fade the opening gap, and use the sign of overnight aggressor flow as a morning signal.

**Test.** Pre-registered bar studies, 8 cells.

**Result.** 0 of 8 cells pass.

**Verdict.** Both fail.

## L0102 · SMT divergence between NQ and ES

*entry · NQ; ES · n/a · closed: no edge · 2026-11 · bar or data study*

![Index divergence: one index makes a new swing low and the other does not](../charts/L0102.svg)

**Idea.** Trade when one index makes a new swing extreme and the other does not (smart-money divergence).

**Test.** Pre-registered bar study, part of 38 cells.

**Result.** Fails as implemented here; 0 of 38 cells pass across the whole group of tests.

**Verdict.** Closed.

## L0103 · Skip or cap a fade when a line sits before the target

*gate · NQ; MES; M2K · 1-min entry; 5/15/60-min lines · closed: no edge · 2026-11*

![Line in the way: skip a fade when an average sits between the entry and the target](../charts/L0103.svg)

**Idea.** When the 5-minute or 15-minute average, a 330-bar average, a VWAP, a prior-day or overnight level, the opening range or a round number lies between entry and target, skip the fade or cap the target one tick in front of the line; also with longer targets.

**Test.** Candle-turn fade entries on NQ 2025-26 in scope, confirmed on NQ 2019-2024, MES and M2K; 34 looks across 16 other lines and 11 position groups.

**Result.** None passed. A 5 or 15-minute line was in the way on 12 % of trades: clear -$0.89 against in the way -$1.51 (gap inside its margin, halves disagree). Whatever the line, price reaches it about 83 % of the time and then goes on to the full target about 83 % of those times.

**Verdict.** Lines in the way do not matter; neither skipping nor capping helps.
