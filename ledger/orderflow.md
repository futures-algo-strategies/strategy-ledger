# Order flow and depth

33 rejected ideas. Columns and units are explained in the README.

## L0176 · ES tick burst and sweep events

*entry · ES · Tick events, 15-minute forward · closed: no edge · 2026-08*

**Idea.** Trade after discrete order-flow events on ES: a burst sweeping three or more levels within 100 milliseconds, a one-minute signed-volume shock, an exhaustion sweep, or a block print of 100 contracts or more.

**Test.** Four pre-registered event types on 17 months of ES trades with aggressor side (2025-01 to 2026-05, 362 sessions), 2025 in sample and 2026 out of sample.

**Result.** The level-sweep burst showed +0.16 point at 15 minutes in sample (t 1.4) and flipped to -0.29 point out of sample; the volume shock, exhaustion sweep and block print were flat (|t| under 0.9). No hour cell survived.

**Verdict.** All four are untradable; the discrete-event axis of futures order flow is closed on this data.

## L0177 · Footprint absorption at a retested level

*gate · SPY · 1-min footprint cells, 15 to 60 minute timers · closed: no edge · 2026-08*

![Absorption at a retest: buy when price retests a flush low without breaking it and the footprint shows absorption](../charts/L0177.svg)

**Idea.** After a flush to a new extreme, when price retests the level without breaking it, enter only if the footprint shows positive aggressor delta at the level and delta drying up (the textbook absorption read).

**Test.** Single pre-registered configuration on 5 years of aggressor-signed SPY footprint cells (1,253 sessions), in-sample and out-of-sample halves.

**Result.** With both conditions true the result was about zero (155 long and 318 short events), and the absorption condition was consistently the worst subset on both sides (long at 60 minutes -2.08 basis points against +3.22 without it).

**Verdict.** No edge as an entry condition; visible aggressive flow into a held level is an anti-signal.

## L0178 · Footprint bar-anatomy features

*study · SPY; ES · 5-min bars · closed: data or code error · 2026-08*

**Idea.** Predict forward returns from where the dollars traded inside a 5-minute bar: the dollar-weighted centre of the bar, how concentrated the cells are, delta imbalance at the extremes, and thickness.

**Test.** Six pre-registered features from 5 years of SPY footprint cells against forward SPY and ES returns, in-sample and out-of-sample, pooled and day-mean statistics.

**Result.** A clean null on all features and horizons; the best implementable number was about 0.5 basis points, about $3.3 a trade against $17.7 of friction. Two features looked like a strong discovery under day-clustered statistics (out-of-sample day t to -7.4, replicated on ES) but the pooled spreads had the opposite sign.

**Verdict.** Null; the apparent discovery was the day-mean artifact.

## L0179 · High-volume-bar break entry

*entry · NQ; YM; RTY · 15-min · closed: did not hold out of sample · 2026-09*

![High-volume bar break: buy when price breaks the high of a bar that printed unusually high volume](../charts/L0179.svg)

**Idea.** Enter on a break of a bar that printed unusually high volume.

**Test.** Re-run after a settings bug had made the first broad-survey result a false null, with placebo and YM and RTY replication.

**Result.** NQ 15-minute long made +$31.6 a contract over its best placebo but in only 4 of 6 years, with no replication on YM or RTY.

**Verdict.** An NQ-only residue; closed.

## L0180 · Break-bar volume on the tight-range failed-breakout short

*gate · NQ · n/a · closed: no edge · 2026-10 · replay engine*

![Failed breakout short, sorted by how loud the breakout bar's volume was](../charts/L0180.svg)

**Idea.** Sort the tight-range failed-breakout short by how loud the breakout bar's volume was.

**Test.** 861 replay-engine trades matched to their break bar, volume terciles within each half, 20 tag permutations.

**Result.** Time-of-day-normalised volume flips sign between halves. Volume against the quiet range bars leans to louder being better (+182 and +127 top minus bottom) but only beats 12 to 16 of 20 permutations in 2025-26.

**Verdict.** A lean only; the shape of the setup is the edge, not the volume.

## L0181 · In-bar rejection (flicker) entry

*entry · NQ; ES; YM; RTY · Tick · closed: no edge · 2026-10*

![In-bar rejection: buy the moment a new low snaps back, before the bar closes](../charts/L0181.svg)

**Idea.** Enter the instant a bar rejects with force instead of waiting for the wick bar to close: a new 20-minute low followed by a 0.5 ATR recovery within 15 seconds, stop one tick past the low, target twice the risk. A second version waited for the level to be retested and held.

**Test.** Pre-registered tick-tape test with a train period and a 2023-and-later test period, about 17,000 NQ trades, random controls and feature quintiles.

**Result.** Test period: NQ -$12.46 a trade (0 of 4 years), ES -$24.32. The early entry helps only on the 29 percent of bars that later close as wicks (NQ +$34 against -$15 for waiting); the rest lose $31. No speed, delta, volume, depth or level feature separates them. The retest version lost $15.41 (NQ) and $23.17 (ES).

**Verdict.** Closed; nothing known at the trigger predicts which rejections hold.

## L0182 · Join, fade or break-retest a squeeze candle

*entry · NQ; MNQ · 1-second inside 1, 3 and 5-min candles · closed: data or code error · 2026-10*

![Squeeze candle: buy a candle that breaks out of a tight box as it speeds up](../charts/L0182.svg)

**Idea.** Jump into a candle breaking out of a tight box when it accelerates and ride it; or fade it; or trade the retest and failure of the box break.

**Test.** 930 NQ days of 1-second bars, pre-registered, 7 trigger tags, 20 condition and level tags, three fill models.

**Result.** Acceleration and burst tags showed +$1.19 per MNQ only when filled inside the trigger second; with a close-of-second fill -$1.33 and next-second -$1.14. All 48 year-by-side-by-fill cells are negative; fades -$1.5 to -$2.3; break-retest-fail -$1.6 to -$3.3. A squeeze candle that has just broken the day's range is the worst bucket.

**Verdict.** The apparent edge was intra-second travel the order never gets; the squeeze candle has no direction.

## L0183 · Large resting orders (walls) in the 10-level book

*entry · NQ; ES · 1-second samples, trades up to 5 minutes · closed: no edge · 2026-10*

![Book wall fade: sell when price arrives one tick in front of a large resting order that is still standing](../charts/L0183.svg)

**Idea.** A wall is a price level 4 to 9 ticks from the inside quote whose displayed size has been at least 5 times the median level size for 10 seconds. Two trades were tested: ride price toward the wall, and fade price when it arrives one tick in front of a wall that is still standing.

**Test.** 10-level depth rebuilt from recorded market-replay files for NQ and ES, 2018-10 to 2026-09, regular hours, with random-time, mirror-level and median-size-level controls; the rebuilt book matched the level-1 quotes on 99.9 % of samples.

**Result.** Walls do not attract price (NQ 45 % reached against 48 % for the control) and do not hold (bounce rate 44 to 45 %, the same as ordinary levels); 16 to 31 % are pulled before contact. Both trades lose: NQ -$13 to -$15 a trade, ES -$24 to -$26. Walls that left the window were still there on return 83 to 91 % of the time but behaved the same.

**Verdict.** Within 2.5 points of the market, big displayed orders neither pull price toward them nor stop it; closed.

## L0184 · Level-1 book scalps (imbalance bursts, icebergs, sweeps)

*entry · NQ; ES · Few-point scalps, 250 ms latency · closed: costs eat the edge · 2026-10*

**Idea.** Scalp a few points from top-of-book events: bursts of order-flow imbalance, iceberg refills and sweeps; also use spread or book imbalance to take or skip other rules' trades and to time execution.

**Test.** Thresholds set on 2018-22 and judged on 2023-26 with 250 milliseconds of latency, on NQ and ES.

**Result.** Every scalp signal lost $15 to $25 a trade on both markets in 0 of 4 years; the sweep had +1.75 ticks at the midpoint but latency cost 2.7; passive fills were about +$2 if all filled but -$27 on through-fills. Book readings failed as take-or-skip and as timing.

**Verdict.** No retail-latency scalp exists in level-1 data.

## L0185 · Ride toward big resting orders far from the market

*entry · NQ · Intraday, 1-second book samples · closed: no edge · 2026-10*

![Order-book magnet: buy toward a large resting order far above the market](../charts/L0185.svg)

**Idea.** Find large resting orders 10 to 200 points from the market in the full order book (at least 10 times the typical level size and 30 contracts, standing for 5 minutes) and enter toward them at market, with a target 2 points in front of the level and a stop 0.4 of the distance the other way.

**Test.** One-month pilot on purchased full order-book data for NQ, September 2026, 18 usable days and 617 far levels, compared with a phantom level at the mirrored price and with random times.

**Result.** No magnet: levels at least 50 points away were reached by the close 31.3 % of the time against 39.6 % for the phantom mirror and 33.9 % for random times, and the largest levels (200 contracts or more) were reached 15 % of the time against 80 % (20 cases). 53 % of levels were pulled before price came within 5 points, and the ride-toward trade lost $46 a contract for levels at least 50 points away. Price bounced at contact 60 % of the time.

**Verdict.** Far resting orders do not attract price; the pre-stated decision rule said to buy no more order-book history for this idea.

## L0186 · Signal-bar volume above its 20-bar average

*gate · NQ; ES · 2-min and 10-min · closed: data or code error · 2026-10 · replay engine*

![Volume gate: take an entry only when the trigger bar's volume is above its 20-bar average](../charts/L0186.svg)

**Idea.** Skip entries whose trigger bar has less volume than its 20-bar average.

**Test.** Python overlay on a rotating set of strategies, then a replay-engine test with seeds on the EMA 8/21 chop cross and a 10-minute pullback long.

**Result.** Python showed the EMA chop cross on 2-minute NQ rising from +$2,300 to +$3,300 a year. In the replay engine it failed: the lift came from trades with no volume reading at the 18:00 reopen that the Python gate passed by default. The pullback long passed on ES but only 18 of 20 seeds on NQ.

**Verdict.** Failed in the replay engine.

**Replay runs.** Every replay-engine run tied to this idea, computed for this edition: one contract a trade, after $3.98 a round trip, whole trade list. "Windows" is the number of contract periods in the list. See the README for the definitions. The viewer (`index.html`) shows a board and an equity curve for each row.

| Run | Market | Windows | Trades | Wins | Net P&L | $ a trade | Profit factor | Sharpe | Max drawdown | Avg win | Avg loss | Largest win | Largest loss | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10-minute pullback long, signal-bar volume at least its average | NQ | 31 | 954 | 36 % | +$283 | $0 | 1.00 | 0.01 | -$9,074 | +$530 | -$299 | +$1,746 | -$6,229 | +0.02 |
| 10-minute pullback long, signal-bar volume at least its average | ES | 31 | 1,303 | 39 % | +$26,527 | +$20 | 1.14 | 0.60 | -$8,106 | +$433 | -$243 | +$2,596 | -$1,716 | +1.71 |
| EMA chop cross, signal-bar volume at least 0.8 times average | NQ | 31 | 946 | 18 % | +$10,655 | +$11 | 1.09 | 0.26 | -$13,023 | +$760 | -$149 | +$3,111 | -$4,529 | +0.73 |
| EMA chop cross, signal-bar volume at least 0.8 times average | ES | 31 | 903 | 19 % | +$17,006 | +$19 | 1.26 | 0.51 | -$6,544 | +$488 | -$90 | +$5,934 | -$3,941 | +1.46 |
| EMA chop cross, signal-bar volume at least 1.0 times average | NQ | 31 | 795 | 18 % | +$10,531 | +$13 | 1.11 | 0.28 | -$8,212 | +$757 | -$148 | +$3,111 | -$4,529 | +0.79 |
| EMA chop cross, signal-bar volume at least 1.0 times average | ES | 31 | 760 | 19 % | +$15,125 | +$20 | 1.27 | 0.50 | -$6,049 | +$489 | -$91 | +$5,934 | -$3,941 | +1.42 |
| EMA chop cross, signal-bar volume at least 1.2 times average | NQ | 31 | 655 | 17 % | +$10,433 | +$16 | 1.14 | 0.33 | -$8,676 | +$749 | -$137 | +$3,111 | -$1,144 | +0.95 |
| EMA chop cross, signal-bar volume at least 1.2 times average | ES | 31 | 638 | 20 % | +$14,748 | +$23 | 1.32 | 0.51 | -$6,006 | +$490 | -$91 | +$5,934 | -$3,941 | +1.45 |
| 10-minute pullback long, no volume gate (base rule) | NQ | 31 | 1,181 | 36 % | -$7,165 | -$6 | 0.97 | -0.15 | -$17,633 | +$518 | -$301 | +$1,746 | -$6,229 | -0.41 |
| 10-minute pullback long, no volume gate (base rule) | ES | 31 | 1,620 | 38 % | +$16,390 | +$10 | 1.07 | 0.32 | -$11,771 | +$432 | -$253 | +$2,759 | -$1,716 | +0.91 |
| EMA 8/21 chop cross, 2-minute bars, no volume gate (base rule) | NQ | 31 | 1,556 | 20 % | +$21,207 | +$14 | 1.11 | 0.41 | -$10,758 | +$669 | -$154 | +$3,111 | -$4,529 | +1.17 |
| EMA 8/21 chop cross, 2-minute bars, no volume gate (base rule) | ES | 31 | 1,542 | 20 % | +$19,875 | +$13 | 1.17 | 0.46 | -$11,047 | +$431 | -$93 | +$5,934 | -$4,441 | +1.32 |
| 10-minute pullback long, random 74 percent of entries kept, seed 1 (control) | NQ | 31 | 1,009 | 36 % | -$8,456 | -$8 | 0.96 | -0.19 | -$13,566 | +$512 | -$298 | +$1,746 | -$6,229 | -0.53 |
| 10-minute pullback long, random 74 percent of entries kept, seed 1 (control) | ES | 31 | 1,410 | 38 % | +$11,726 | +$8 | 1.05 | 0.26 | -$10,842 | +$428 | -$244 | +$2,271 | -$1,716 | +0.73 |
| 10-minute pullback long, random 74 percent of entries kept, seed 10 (control) | NQ | 31 | 1,023 | 36 % | -$5,397 | -$5 | 0.97 | -0.12 | -$18,525 | +$519 | -$298 | +$1,746 | -$6,229 | -0.33 |
| 10-minute pullback long, random 74 percent of entries kept, seed 10 (control) | ES | 31 | 1,396 | 39 % | +$14,556 | +$10 | 1.07 | 0.32 | -$11,260 | +$424 | -$250 | +$2,596 | -$1,716 | +0.93 |
| 10-minute pullback long, random 74 percent of entries kept, seed 11 (control) | NQ | 31 | 1,014 | 36 % | -$4,641 | -$5 | 0.98 | -0.10 | -$12,872 | +$513 | -$299 | +$1,391 | -$6,229 | -0.29 |
| 10-minute pullback long, random 74 percent of entries kept, seed 11 (control) | ES | 31 | 1,396 | 38 % | +$17,931 | +$13 | 1.08 | 0.39 | -$9,844 | +$434 | -$246 | +$2,596 | -$1,716 | +1.13 |
| 10-minute pullback long, random 74 percent of entries kept, seed 12 (control) | NQ | 31 | 1,030 | 35 % | -$11,614 | -$11 | 0.94 | -0.25 | -$15,778 | +$516 | -$301 | +$1,396 | -$6,229 | -0.71 |
| 10-minute pullback long, random 74 percent of entries kept, seed 12 (control) | ES | 31 | 1,380 | 38 % | +$8,320 | +$6 | 1.04 | 0.19 | -$10,934 | +$421 | -$249 | +$2,271 | -$1,716 | +0.54 |
| 10-minute pullback long, random 74 percent of entries kept, seed 13 (control) | NQ | 31 | 1,020 | 35 % | -$11,265 | -$11 | 0.94 | -0.26 | -$14,754 | +$520 | -$301 | +$1,746 | -$6,184 | -0.71 |
| 10-minute pullback long, random 74 percent of entries kept, seed 13 (control) | ES | 31 | 1,398 | 38 % | +$7,436 | +$5 | 1.03 | 0.16 | -$11,333 | +$426 | -$250 | +$2,759 | -$1,716 | +0.44 |
| 10-minute pullback long, random 74 percent of entries kept, seed 14 (control) | NQ | 31 | 1,010 | 35 % | -$13,490 | -$13 | 0.93 | -0.31 | -$17,448 | +$512 | -$298 | +$1,746 | -$6,229 | -0.86 |
| 10-minute pullback long, random 74 percent of entries kept, seed 14 (control) | ES | 31 | 1,389 | 39 % | +$11,784 | +$8 | 1.05 | 0.24 | -$15,239 | +$425 | -$254 | +$2,759 | -$1,716 | +0.70 |
| 10-minute pullback long, random 74 percent of entries kept, seed 15 (control) | NQ | 31 | 1,008 | 35 % | -$2,372 | -$2 | 0.99 | -0.06 | -$13,495 | +$522 | -$285 | +$1,396 | -$704 | -0.16 |
| 10-minute pullback long, random 74 percent of entries kept, seed 15 (control) | ES | 31 | 1,402 | 38 % | +$15,045 | +$11 | 1.07 | 0.33 | -$10,528 | +$429 | -$246 | +$2,759 | -$1,716 | +0.95 |
| 10-minute pullback long, random 74 percent of entries kept, seed 16 (control) | NQ | 31 | 1,021 | 36 % | -$11,439 | -$11 | 0.94 | -0.25 | -$19,607 | +$510 | -$299 | +$1,746 | -$6,184 | -0.70 |
| 10-minute pullback long, random 74 percent of entries kept, seed 16 (control) | ES | 31 | 1,406 | 38 % | +$10,254 | +$7 | 1.05 | 0.21 | -$9,282 | +$431 | -$249 | +$2,759 | -$1,704 | +0.61 |
| 10-minute pullback long, random 74 percent of entries kept, seed 17 (control) | NQ | 31 | 994 | 36 % | -$7,196 | -$7 | 0.96 | -0.16 | -$12,038 | +$507 | -$300 | +$1,746 | -$6,229 | -0.45 |
| 10-minute pullback long, random 74 percent of entries kept, seed 17 (control) | ES | 31 | 1,408 | 38 % | +$18,784 | +$13 | 1.09 | 0.38 | -$7,970 | +$437 | -$252 | +$2,759 | -$1,716 | +1.09 |
| 10-minute pullback long, random 74 percent of entries kept, seed 18 (control) | NQ | 31 | 1,011 | 35 % | -$13,989 | -$14 | 0.93 | -0.31 | -$16,428 | +$520 | -$306 | +$1,746 | -$6,229 | -0.87 |
| 10-minute pullback long, random 74 percent of entries kept, seed 18 (control) | ES | 31 | 1,379 | 38 % | +$8,462 | +$6 | 1.04 | 0.18 | -$12,637 | +$424 | -$249 | +$2,596 | -$1,716 | +0.52 |
| 10-minute pullback long, random 74 percent of entries kept, seed 19 (control) | NQ | 31 | 998 | 36 % | +$6,618 | +$7 | 1.04 | 0.16 | -$13,340 | +$530 | -$289 | +$1,391 | -$699 | +0.44 |
| 10-minute pullback long, random 74 percent of entries kept, seed 19 (control) | ES | 31 | 1,366 | 38 % | +$16,576 | +$12 | 1.08 | 0.36 | -$9,925 | +$427 | -$247 | +$2,596 | -$1,704 | +1.03 |
| 10-minute pullback long, random 74 percent of entries kept, seed 2 (control) | NQ | 31 | 1,013 | 38 % | +$6,938 | +$7 | 1.04 | 0.15 | -$13,752 | +$523 | -$303 | +$1,746 | -$6,184 | +0.42 |
| 10-minute pullback long, random 74 percent of entries kept, seed 2 (control) | ES | 31 | 1,391 | 39 % | +$27,976 | +$20 | 1.13 | 0.58 | -$7,257 | +$442 | -$247 | +$2,759 | -$1,716 | +1.67 |
| 10-minute pullback long, random 74 percent of entries kept, seed 20 (control) | NQ | 31 | 1,024 | 36 % | -$3,331 | -$3 | 0.98 | -0.07 | -$14,434 | +$521 | -$301 | +$1,396 | -$6,229 | -0.20 |
| 10-minute pullback long, random 74 percent of entries kept, seed 20 (control) | ES | 31 | 1,404 | 38 % | +$7,012 | +$5 | 1.03 | 0.16 | -$13,690 | +$416 | -$249 | +$2,271 | -$1,704 | +0.45 |
| 10-minute pullback long, random 74 percent of entries kept, seed 3 (control) | NQ | 31 | 1,008 | 36 % | -$13,057 | -$13 | 0.93 | -0.30 | -$18,090 | +$508 | -$308 | +$1,746 | -$6,184 | -0.82 |
| 10-minute pullback long, random 74 percent of entries kept, seed 3 (control) | ES | 31 | 1,380 | 39 % | +$19,083 | +$14 | 1.09 | 0.41 | -$8,809 | +$423 | -$250 | +$2,759 | -$1,654 | +1.17 |
| 10-minute pullback long, random 74 percent of entries kept, seed 4 (control) | NQ | 31 | 1,003 | 36 % | -$8,842 | -$9 | 0.95 | -0.20 | -$12,854 | +$514 | -$301 | +$1,396 | -$6,229 | -0.54 |
| 10-minute pullback long, random 74 percent of entries kept, seed 4 (control) | ES | 31 | 1,373 | 38 % | +$11,860 | +$9 | 1.06 | 0.25 | -$10,939 | +$430 | -$248 | +$2,759 | -$1,716 | +0.73 |
| 10-minute pullback long, random 74 percent of entries kept, seed 5 (control) | NQ | 31 | 1,022 | 36 % | -$8,923 | -$9 | 0.96 | -0.20 | -$20,188 | +$520 | -$309 | +$1,746 | -$6,229 | -0.55 |
| 10-minute pullback long, random 74 percent of entries kept, seed 5 (control) | ES | 31 | 1,400 | 38 % | +$13,890 | +$10 | 1.06 | 0.29 | -$10,157 | +$428 | -$250 | +$2,759 | -$1,716 | +0.82 |
| 10-minute pullback long, random 74 percent of entries kept, seed 6 (control) | NQ | 31 | 1,011 | 35 % | -$14,104 | -$14 | 0.93 | -0.32 | -$18,117 | +$510 | -$300 | +$1,746 | -$6,184 | -0.90 |
| 10-minute pullback long, random 74 percent of entries kept, seed 6 (control) | ES | 31 | 1,376 | 38 % | +$10,424 | +$8 | 1.05 | 0.22 | -$14,117 | +$431 | -$252 | +$2,759 | -$1,716 | +0.63 |
| 10-minute pullback long, random 74 percent of entries kept, seed 7 (control) | NQ | 31 | 1,031 | 36 % | -$7,873 | -$8 | 0.96 | -0.17 | -$17,369 | +$518 | -$303 | +$1,746 | -$6,229 | -0.48 |
| 10-minute pullback long, random 74 percent of entries kept, seed 7 (control) | ES | 31 | 1,376 | 38 % | +$5,149 | +$4 | 1.02 | 0.11 | -$11,762 | +$420 | -$247 | +$2,759 | -$1,716 | +0.33 |
| 10-minute pullback long, random 74 percent of entries kept, seed 8 (control) | NQ | 31 | 978 | 36 % | -$10,992 | -$11 | 0.94 | -0.26 | -$18,934 | +$509 | -$297 | +$1,746 | -$6,229 | -0.71 |
| 10-minute pullback long, random 74 percent of entries kept, seed 8 (control) | ES | 31 | 1,379 | 39 % | +$17,912 | +$13 | 1.08 | 0.37 | -$8,109 | +$435 | -$252 | +$2,759 | -$1,716 | +1.06 |
| 10-minute pullback long, random 74 percent of entries kept, seed 9 (control) | NQ | 31 | 1,007 | 36 % | -$1,453 | -$1 | 0.99 | -0.03 | -$11,371 | +$525 | -$297 | +$1,746 | -$6,229 | -0.09 |
| 10-minute pullback long, random 74 percent of entries kept, seed 9 (control) | ES | 31 | 1,363 | 39 % | +$21,725 | +$16 | 1.10 | 0.46 | -$11,098 | +$432 | -$249 | +$2,759 | -$1,716 | +1.32 |
| EMA chop cross, random 58 percent of entries kept, seed 1 (control) | NQ | 31 | 909 | 21 % | +$6,047 | +$7 | 1.05 | 0.16 | -$8,227 | +$648 | -$161 | +$3,001 | -$4,529 | +0.44 |
| EMA chop cross, random 58 percent of entries kept, seed 1 (control) | ES | 31 | 887 | 21 % | +$6,745 | +$8 | 1.09 | 0.19 | -$9,605 | +$414 | -$103 | +$5,934 | -$4,441 | +0.54 |
| EMA chop cross, random 58 percent of entries kept, seed 10 (control) | NQ | 31 | 920 | 21 % | +$8,973 | +$10 | 1.08 | 0.22 | -$11,065 | +$646 | -$159 | +$2,596 | -$4,529 | +0.64 |
| EMA chop cross, random 58 percent of entries kept, seed 10 (control) | ES | 31 | 903 | 19 % | -$44 | $0 | 1.00 | -0.00 | -$12,126 | +$420 | -$101 | +$2,821 | -$4,441 | -0.00 |
| EMA chop cross, random 58 percent of entries kept, seed 11 (control) | NQ | 31 | 940 | 19 % | -$3,666 | -$4 | 0.97 | -0.10 | -$10,855 | +$620 | -$153 | +$3,001 | -$4,529 | -0.28 |
| EMA chop cross, random 58 percent of entries kept, seed 11 (control) | ES | 31 | 923 | 21 % | +$20,914 | +$23 | 1.33 | 0.60 | -$6,298 | +$435 | -$87 | +$5,934 | -$3,941 | +1.72 |
| EMA chop cross, random 58 percent of entries kept, seed 12 (control) | NQ | 31 | 909 | 20 % | +$3,377 | +$4 | 1.03 | 0.09 | -$9,988 | +$644 | -$151 | +$3,001 | -$4,529 | +0.26 |
| EMA chop cross, random 58 percent of entries kept, seed 12 (control) | ES | 31 | 917 | 20 % | +$16,838 | +$18 | 1.26 | 0.46 | -$7,758 | +$452 | -$88 | +$5,934 | -$3,941 | +1.32 |
| EMA chop cross, random 58 percent of entries kept, seed 13 (control) | NQ | 31 | 915 | 21 % | +$10,658 | +$12 | 1.09 | 0.26 | -$7,667 | +$650 | -$158 | +$3,111 | -$4,529 | +0.74 |
| EMA chop cross, random 58 percent of entries kept, seed 13 (control) | ES | 31 | 925 | 21 % | +$18,931 | +$20 | 1.28 | 0.51 | -$5,501 | +$452 | -$93 | +$5,934 | -$3,941 | +1.47 |
| EMA chop cross, random 58 percent of entries kept, seed 14 (control) | NQ | 31 | 889 | 19 % | +$7,737 | +$9 | 1.07 | 0.19 | -$11,305 | +$725 | -$156 | +$3,001 | -$3,964 | +0.55 |
| EMA chop cross, random 58 percent of entries kept, seed 14 (control) | ES | 31 | 851 | 20 % | +$13,401 | +$16 | 1.21 | 0.37 | -$8,010 | +$456 | -$94 | +$5,934 | -$4,441 | +1.05 |
| EMA chop cross, random 58 percent of entries kept, seed 15 (control) | NQ | 31 | 919 | 20 % | +$14,367 | +$16 | 1.13 | 0.35 | -$10,021 | +$681 | -$152 | +$3,111 | -$4,529 | +0.99 |
| EMA chop cross, random 58 percent of entries kept, seed 15 (control) | ES | 31 | 887 | 22 % | +$21,682 | +$24 | 1.33 | 0.70 | -$7,731 | +$447 | -$94 | +$4,034 | -$3,941 | +1.99 |
| EMA chop cross, random 58 percent of entries kept, seed 16 (control) | NQ | 31 | 927 | 21 % | +$18,076 | +$19 | 1.16 | 0.44 | -$12,258 | +$695 | -$158 | +$3,001 | -$4,529 | +1.25 |
| EMA chop cross, random 58 percent of entries kept, seed 16 (control) | ES | 31 | 916 | 19 % | +$15,542 | +$17 | 1.24 | 0.46 | -$8,905 | +$453 | -$87 | +$5,934 | -$4,441 | +1.32 |
| EMA chop cross, random 58 percent of entries kept, seed 17 (control) | NQ | 31 | 905 | 20 % | +$11,163 | +$12 | 1.09 | 0.26 | -$11,825 | +$702 | -$164 | +$3,111 | -$4,529 | +0.73 |
| EMA chop cross, random 58 percent of entries kept, seed 17 (control) | ES | 31 | 964 | 20 % | +$14,463 | +$15 | 1.20 | 0.38 | -$11,601 | +$460 | -$95 | +$5,934 | -$4,441 | +1.08 |
| EMA chop cross, random 58 percent of entries kept, seed 18 (control) | NQ | 31 | 935 | 21 % | +$12,374 | +$13 | 1.11 | 0.31 | -$9,738 | +$651 | -$155 | +$3,001 | -$4,529 | +0.89 |
| EMA chop cross, random 58 percent of entries kept, seed 18 (control) | ES | 31 | 870 | 21 % | +$17,687 | +$20 | 1.30 | 0.56 | -$5,482 | +$424 | -$85 | +$5,934 | -$1,916 | +1.61 |
| EMA chop cross, random 58 percent of entries kept, seed 19 (control) | NQ | 31 | 939 | 19 % | +$11,173 | +$12 | 1.10 | 0.28 | -$12,382 | +$689 | -$151 | +$3,001 | -$3,319 | +0.81 |
| EMA chop cross, random 58 percent of entries kept, seed 19 (control) | ES | 31 | 892 | 19 % | +$4,912 | +$6 | 1.08 | 0.19 | -$10,395 | +$405 | -$90 | +$2,821 | -$3,941 | +0.54 |
| EMA chop cross, random 58 percent of entries kept, seed 2 (control) | NQ | 31 | 944 | 20 % | +$11,683 | +$12 | 1.11 | 0.32 | -$6,552 | +$652 | -$146 | +$2,536 | -$3,319 | +0.91 |
| EMA chop cross, random 58 percent of entries kept, seed 2 (control) | ES | 31 | 905 | 23 % | +$24,048 | +$27 | 1.39 | 0.72 | -$8,819 | +$414 | -$89 | +$5,934 | -$3,941 | +2.07 |
| EMA chop cross, random 58 percent of entries kept, seed 20 (control) | NQ | 31 | 931 | 19 % | +$3,935 | +$4 | 1.03 | 0.10 | -$14,954 | +$678 | -$152 | +$3,111 | -$4,529 | +0.28 |
| EMA chop cross, random 58 percent of entries kept, seed 20 (control) | ES | 31 | 938 | 19 % | +$604 | +$1 | 1.01 | 0.02 | -$11,862 | +$378 | -$90 | +$4,034 | -$4,441 | +0.06 |
| EMA chop cross, random 58 percent of entries kept, seed 3 (control) | NQ | 31 | 905 | 19 % | -$5,277 | -$6 | 0.96 | -0.13 | -$12,661 | +$664 | -$163 | +$3,111 | -$4,529 | -0.37 |
| EMA chop cross, random 58 percent of entries kept, seed 3 (control) | ES | 31 | 881 | 19 % | +$4,719 | +$5 | 1.07 | 0.13 | -$11,122 | +$457 | -$100 | +$5,934 | -$4,441 | +0.36 |
| EMA chop cross, random 58 percent of entries kept, seed 4 (control) | NQ | 31 | 906 | 20 % | +$4,414 | +$5 | 1.04 | 0.11 | -$11,870 | +$651 | -$152 | +$3,111 | -$4,529 | +0.32 |
| EMA chop cross, random 58 percent of entries kept, seed 4 (control) | ES | 31 | 916 | 20 % | +$14,042 | +$15 | 1.21 | 0.42 | -$10,004 | +$432 | -$90 | +$5,934 | -$4,441 | +1.19 |
| EMA chop cross, random 58 percent of entries kept, seed 5 (control) | NQ | 31 | 921 | 20 % | +$13,314 | +$14 | 1.12 | 0.32 | -$10,485 | +$693 | -$155 | +$3,111 | -$4,529 | +0.91 |
| EMA chop cross, random 58 percent of entries kept, seed 5 (control) | ES | 31 | 911 | 21 % | +$29,799 | +$33 | 1.49 | 0.85 | -$3,621 | +$472 | -$85 | +$5,934 | -$1,441 | +2.43 |
| EMA chop cross, random 58 percent of entries kept, seed 6 (control) | NQ | 31 | 930 | 21 % | +$6,519 | +$7 | 1.06 | 0.17 | -$7,890 | +$627 | -$157 | +$3,001 | -$4,529 | +0.49 |
| EMA chop cross, random 58 percent of entries kept, seed 6 (control) | ES | 31 | 913 | 20 % | +$9,254 | +$10 | 1.15 | 0.37 | -$5,245 | +$399 | -$86 | +$4,034 | -$2,954 | +1.06 |
| EMA chop cross, random 58 percent of entries kept, seed 7 (control) | NQ | 31 | 952 | 21 % | +$14,566 | +$15 | 1.12 | 0.35 | -$9,599 | +$680 | -$157 | +$3,111 | -$4,529 | +1.00 |
| EMA chop cross, random 58 percent of entries kept, seed 7 (control) | ES | 31 | 917 | 21 % | +$10,663 | +$12 | 1.16 | 0.35 | -$9,460 | +$411 | -$93 | +$5,934 | -$3,941 | +0.99 |
| EMA chop cross, random 58 percent of entries kept, seed 8 (control) | NQ | 31 | 933 | 20 % | +$9,762 | +$10 | 1.09 | 0.26 | -$6,989 | +$652 | -$147 | +$2,596 | -$4,529 | +0.75 |
| EMA chop cross, random 58 percent of entries kept, seed 8 (control) | ES | 31 | 883 | 20 % | +$7,211 | +$8 | 1.11 | 0.28 | -$6,154 | +$407 | -$89 | +$4,034 | -$2,954 | +0.80 |
| EMA chop cross, random 58 percent of entries kept, seed 9 (control) | NQ | 31 | 897 | 19 % | +$11,880 | +$13 | 1.11 | 0.30 | -$8,093 | +$694 | -$149 | +$3,001 | -$4,529 | +0.87 |
| EMA chop cross, random 58 percent of entries kept, seed 9 (control) | ES | 31 | 901 | 21 % | +$12,789 | +$14 | 1.20 | 0.45 | -$5,496 | +$417 | -$90 | +$4,034 | -$2,954 | +1.29 |
| Random entry, chop-cross bracket, no volume gate (control) | NQ | 31 | 14,771 | 16 % | -$129,754 | -$9 | 0.92 | -1.06 | -$132,065 | +$598 | -$124 | +$3,441 | -$2,779 | -3.03 |
| Random entry, chop-cross bracket, no volume gate (control) | ES | 31 | 14,983 | 14 % | -$136,945 | -$9 | 0.85 | -1.83 | -$138,930 | +$365 | -$72 | +$3,996 | -$916 | -5.24 |
| Random entry, chop-cross bracket, volume gate at 1.0 times average (control) | NQ | 31 | 5,737 | 16 % | -$33,923 | -$6 | 0.94 | -0.44 | -$38,963 | +$621 | -$125 | +$3,396 | -$2,779 | -1.26 |
| Random entry, chop-cross bracket, volume gate at 1.0 times average (control) | ES | 31 | 5,783 | 14 % | -$47,566 | -$8 | 0.87 | -1.04 | -$53,092 | +$386 | -$71 | +$3,996 | -$804 | -2.97 |
| Random entry, pullback-long bracket, no volume gate (control) | NQ | 31 | 1,320 | 37 % | -$5,144 | -$4 | 0.98 | -0.09 | -$34,077 | +$600 | -$358 | +$1,781 | -$6,234 | -0.25 |
| Random entry, pullback-long bracket, no volume gate (control) | ES | 31 | 1,850 | 36 % | -$2,126 | -$1 | 0.99 | -0.03 | -$23,994 | +$519 | -$289 | +$3,359 | -$1,716 | -0.10 |
| Random entry, pullback-long bracket, volume gate at 1.0 times average (control) | NQ | 31 | 559 | 36 % | -$7,965 | -$14 | 0.93 | -0.24 | -$13,226 | +$559 | -$333 | +$1,591 | -$709 | -0.68 |
| Random entry, pullback-long bracket, volume gate at 1.0 times average (control) | ES | 31 | 796 | 36 % | -$6,318 | -$8 | 0.96 | -0.16 | -$18,776 | +$486 | -$280 | +$2,684 | -$1,716 | -0.46 |


## L0187 · Tape delta and cumulative delta (CVD) as gate and as divergence signal

*gate · NQ · 5-min, 30-min, session · closed: no edge · 2026-10*

![Delta divergence: buy when price makes a lower low but cumulative delta makes a higher low](../charts/L0187.svg)

**Idea.** Use aggressor-signed volume: the signal bar's delta as a take or skip switch, cumulative delta share at entry as a gate on every rule, and price against cumulative-delta swing divergence as an entry.

**Test.** Per-minute signed volume 2018-10 to 2026-09; divergence entry in three periods; the gate on 11 rule lists, 33 cells, passing only if extreme in both halves.

**Result.** Divergence entry: -$7, +$13 and +$7 a trade (t 0.36). Gate: 0 of 33 pass; cells extreme in one half reverse in the other. Divergence has now failed in two forms, and six flow or volume divergence forms have been tried in all.

**Verdict.** Cumulative delta is closed as a gate and as a signal.

## L0188 · 'Rush' (fast move) as an exit or entry signal

*study · NQ; MES; M2K · 5 to 15 seconds · closed: no edge · 2026-11*

**Idea.** Treat a move of 0.6 to 1.0 ATR within 5 to 15 seconds as a signal: exit a fade when it runs against the trade, or use it as an entry to join or to reverse.

**Test.** 9,005 NQ fades 2025-26 for the exit; 11,738 rush events for the entry; both confirmed on NQ 2019-2024, MES and M2K.

**Result.** Exit at a 0.6 ATR rush: -$0.41 a micro contract on 2025-26 and -$0.19 on 2019-2024; holding through recovers about 1 to 2.5 a cut trade, and speed adds nothing over the same drop taken slowly. Entry: join -$1.58 and reverse -$1.43, every older cell -$1.3 to -$2.0.

**Verdict.** Detectable but of no use: the rush is the loss, and it predicts nothing in either direction.

## L0189 · Buy-share band and raw-above-smoothed trigger on fades

*gate · NQ; MNQ · 15-second and smoothed share · closed: no edge · 2026-11*

![Buy-share trigger on a fade: buy when the raw 15-second buy share crosses above its smoothed line](../charts/L0189.svg)

**Idea.** Fade when the trade's side leads a little (smoothed buy share 50 to 55 %) and trigger when the raw 15-second share crosses above the smoothed line.

**Test.** 9,186 random fade moments 2025-26 as a filter; 874 days 2023-2026 as a first-qualifying trigger.

**Result.** As a filter the 50-55 band is the worst (-$2.76 per MNQ against -$0.68 overall). As a trigger: baseline -$1.73 a trade, band -$1.79, cross -$1.88, both -$1.95; 0 of 4 years positive.

**Verdict.** Mechanically the reverse of what hand-picked entries had suggested; cues that mark selected entries do not carry to blind entries.

## L0190 · Cumulative volume delta and price divergence

*entry · NQ; MNQ · 1- to 30-min · closed: no edge · 2026-11*

![Classic delta divergence: buy a new price low when cumulative delta makes a higher low](../charts/L0190.svg)

**Idea.** Use net buying minus selling volume (cumulative delta) to predict price, including the classic divergence: a new price low while delta makes a higher low means buy.

**Test.** 129,371 one-minute regular-hours moments on 454 days, delta over 1 to 30 minutes and since the open against the next 1 to 15 minutes.

**Result.** Every rank correlation is below 0.02 in both years. Divergence longs make -$1.88 (plus or minus 0.52, 5,633 cases) against -$1.19 when delta confirms; bear-divergence shorts make -$0.40 (plus or minus 0.43, 7,100).

**Verdict.** Cumulative delta carries no directional or fade information.

## L0191 · Delta-led continuation after absorption

*entry · MNQ; NQ; ES; RTY · 1-min close, 3-minute hold · closed: costs eat the edge · 2026-11*

*As reported, not re-verified: 1,291 trades*

![Delta-led continuation: buy when cumulative delta makes a new high while price is still below its own high](../charts/L0191.svg)

**Idea.** In regular hours with ATR at least 14, when cumulative delta makes a new swing extreme while price is 0.25 ATR or more off its extreme, enter in the direction of the delta at the 1-minute close and exit after 3 minutes.

**Test.** Pre-stated trade test with fills at the bid or ask and $1.04 costs, MNQ 2019 to 2026 (1,291 trades) plus NQ, ES and RTY tapes.

**Result.** The exploratory statistic showed 2.6 points of continuation in 3 minutes (t -3.3 versus control). As a trade MNQ made +$2.09 plus or minus 1.56 per MNQ, with all the profit when ATR was 30 or more; NQ's own tape +$0.05, ES -$1.95 and RTY -$1.50.

**Verdict.** Failed with no transfer to other tapes; the continuation is specific to the MNQ tape and too small after the spread.

## L0192 · Delta-panel filters and early cut on opposing pace

*gate · NQ; MNQ · n/a · closed: no edge · 2026-11*

**Idea.** Filter fade entries by twelve delta-panel readings (divergence, delta against, big blocks, absorption, quiet), and cut a trade early when it is a set distance against with pace against.

**Test.** 11,788 mechanical fires for the readings; 136 early-cut cells on two entry forms.

**Result.** Readings: 0 pass, all gaps under t 1.8 per half. Early cut: 0 pass; cut trades end where the plain bracket ends on the same trades, and 17 to 38 % of cut trades would have reached the target.

**Verdict.** Being against with pace against carries no information about what happens next.

## L0193 · Enter now on a recent with-block instead of waiting

*entry · NQ; MES; M2K · 5-second pace blocks · closed: no edge · 2026-11*

**Idea.** If the latest bright 5-second pace block in the last 30 seconds was with the trade, enter at once rather than waiting for the next burst.

**Test.** Arms at the signal second and 30 seconds later on NQ 2025-26 and 2019-2024, MES and M2K, scored as now minus wait per arm.

**Result.** NQ 2025-26 +$0.12 and +$0.59 (inside margins); NQ 2019-2024 -$0.45 and +$0.03; MES and M2K negative; outside regular hours -$3.54.

**Verdict.** Not shown to help, and worse outside regular hours.

## L0194 · Fading when the other side's pace is exhausted

*gate · NQ; MNQ · 60- to 300-second windows · closed: no edge · 2026-11*

![Exhaustion fade: sell a rise only once the buyers' volume pace has peaked and dropped by half](../charts/L0194.svg)

**Idea.** Fade only once the other side's volume pace has peaked and dropped by half, read as exhaustion.

**Test.** 9,210 mechanical fade moments, peak measured over 60, 120 and 300 seconds.

**Result.** Exhausted moments make -$1.16 (plus or minus 0.66, 4,316 moments) against +$0.98 (plus or minus 1.05, 1,461) when the other side is still pushing; every rank correlation is below 0.09.

**Verdict.** Not a signal; if anything fading while the other side still pushes is better.

## L0195 · Joins (and fades) beyond 2 and 3 ATR on a pace signal

*entry · NQ; MES; M2K · 1-min · closed: no edge · 2026-11*

![Stretch join: buy with the move once price is more than 2 ATR from its average](../charts/L0195.svg)

**Idea.** Beyond 2 ATR (and beyond 3 ATR) from the 1-minute average, join the move when the other side's pace is exhausted, or when the stretched side's pace is exhausted; also wait for a strong push after a selling or buying climax; compared with fading at the same moments.

**Zones.** Not a higher-timeframe price zone. Here the zone is a distance from a moving average, measured in ATR (average true range), so it moves with price. [How zones are built](../zones.md)

**Test.** NQ 2025-01 to 2026-09 and 2019-2024, MES and M2K, candle-turn entry with the scalp bracket; 1,885 zone starts for the 3 ATR climax test.

**Result.** 0 of 6 headline cells at 2 ATR and 0 of 6 at 3 ATR. Joins made -$1.28 to -$1.82 a micro in scope at 2 ATR and -$1.64 to -$4.75 at 3 ATR; the fade at the same moments lost less (-$0.69 and +$0.04). Waiting for the push after a climax made -$2.15 against about zero for entering at the zone start.

**Verdict.** No join entry works; a stronger climax is worse, and the fade beyond 3 ATR is breakeven at best.

## L0196 · Order-book refill speed after a sweep

*entry · NQ; ES · Event time, 30 s to 10 min exits · closed: costs eat the edge · 2026-11*

**Idea.** After one aggressive order sweeps three or more displayed price levels, classify whether the book refills fast or slowly (counted in book updates, not milliseconds) and trade the direction that follows.

**Test.** Pre-registered on 10-level depth data for NQ and ES 2019 to 2026 (2.0 million NQ sweeps, 143,000 ES sweeps), frozen on 2019-22 and judged on 2023-26, costs of a tick each side plus $3.98.

**Result.** 0 of 20 judged cells passed. Slow minus fast refill moved NQ -0.26 to -0.51 ticks and ES about +0.2 ticks; all 12 trading cells lost $11 to $37 a contract because the gross move was under 1 tick against 2.3 to 2.8 ticks of cost. Fading NQ sweeps after a fast refill was real but worth $1 against $13.98 of cost.

**Verdict.** Not supported as a signal; true only as a description.

## L0197 · Pace flip and tall flip as a reversal trigger

*entry · NQ; MNQ · 5-second blocks · closed: no edge · 2026-11*

![Pace flip: enter a reversal when strong pace on one side flips to the other](../charts/L0197.svg)

**Idea.** Enter a reversal when strong pace on one side flips to the other; a tall flip requires the prior opposite run to be large.

**Test.** 2019-2026: 27 lines on one definition, 30 on a second definition that matches the indicator panel exactly, then 120 cells for the tall flip alone.

**Result.** 0 of 27, 0 of 30 and 0 of 120 pass. Ordinary flips have no drift; the tall flip drifts +1.07 points at 5 minutes in regular hours but holds net +$0.94 +-2.31 per MNQ; overnight no drift at all.

**Verdict.** Closed.

## L0198 · Pace flip entry after a 3 ATR stretch ('stretch fade')

*entry · NQ; MES; M2K · 1-min · closed: no edge · 2026-11*

*As reported, not re-verified: 69 % wins*

![Stretch fade: after price is 3 ATR or more from its average, buy when the buyers' pace takes the lead](../charts/L0198.svg)

**Idea.** After price has been 3 ATR or more from the 1-minute average, enter the fade at market the first second the fading side's pace takes the lead (four trigger strengths).

**Test.** Regular-hours NQ 2025-01 to 2026-09, NQ 2019-2024, MES and M2K, pre-stated.

**Result.** 0 of 8: -$2.14 to -$2.82 a micro contract with 67 to 69 % wins, both halves negative in every cell; NQ 2019-2024 -$1.18 to -$1.69. Worse than the touch plus candle turn at 3 ATR.

**Verdict.** Fail: a pace-flip entry pays up after the bounce has started. A 'stretch fade' option was built into the bot but left off.

## L0199 · Pace split (buy and sell volume pace) as a mechanical filter

*gate · NQ; MNQ · 15 s and 60 s · closed: no edge · 2026-11*

**Idea.** Split the 15-second and 60-second volume pace into buying and selling volume and use the share on the trade's side to filter mechanical fade and join entries, or as an exit.

**Test.** 45 mechanical rule lines on NQ from 2023 to 2026-11-05 with pre-stated rules, 135 cells; 9,210 mechanical fade moments; 38 pace-based exit rules.

**Result.** 0 of 135 cells pass and there is no tilt (fades with the burst against them -$3.10, two-sided -$2.23, with them -$2.40 a trade; rank correlation of share with outcome about 0). Good pace hurt mechanical fades (-$2.05 against -$0.40). Pace as an exit: 0 of 38 rules.

**Verdict.** No use as a mechanical filter or exit; do not re-test.

## L0200 · Pace-block colour flips (red run then green)

*entry · NQ; MNQ · 5- and 15-second blocks · closed: no edge · 2026-11*

![Block flip: buy the first buyer-dominated block after a run of seller-dominated blocks](../charts/L0200.svg)

**Idea.** After a run of clock blocks dominated by sellers, buy the first block dominated by buyers (and the mirror).

**Test.** Regular hours 2025-26: 133k flips each way on 457 days with an assumed block definition, then 77,519 flips on 455 days with the chart indicator's real definition.

**Result.** The 60-second drift after a flip is 0.0 points and price is up 47 to 52 % of the time for every run length; every scalp bracket earns only its cost, about -$1.5 an MNQ.

**Verdict.** No directional information.

## L0201 · Pace-burst reversal entry without a stretch band

*entry · NQ · 7.5-second to 4-minute pace windows · closed: no edge · 2026-11*

![Pace-burst reversal: buy when selling pace has peaked and halved and buying pace takes over](../charts/L0201.svg)

**Idea.** Go long when selling pace peaked and has halved and buying pace takes over (mirror for shorts), anywhere on the chart, with a scalp bracket or pace-based exits.

**Test.** NQ ticks 2025-01 to 2026-09, 661,000 signals; a staged search of 32 cells fitted on 2025 and read on 2026.

**Result.** 0 candidates. All hours every cell was gross -$1.0 to -$2.4 and net -$2.0 to -$3.5 a contract; the hold-until-flip exits that looked positive in 2025 were negative in 4 of 5 cells in 2026.

**Verdict.** The pace mechanic alone has no direction.

## L0202 · Peak and trough slope lines of the share panel

*study · NQ · 1-min samples · closed: no edge · 2026-11*

**Idea.** Use expanding or contracting slope lines through the share panel's peaks and troughs to predict direction or range.

**Test.** 323,874 one-minute samples over 948 days.

**Result.** Direction nothing (day t -1.4 to +0.5, halves disagree). Expanding slopes give a forward 15-minute range about 2 % larger (day t +4.9).

**Verdict.** Real on range but far too small to use.

## L0203 · Price vs cumulative-delta divergence as a fade read

*gate · MNQ; NQ · 5-second blocks since the 1-min VWMA(21) cross · closed: no edge · 2026-11*

![Delta divergence fade: sell when price is at the top of its range but cumulative delta is not](../charts/L0203.svg)

**Idea.** Since the last 1-minute close crossed the 21-bar volume-weighted average, compare where price and cumulative delta sit in their ranges; fade when price is at an extreme but delta is not (divergence) or when delta makes a new extreme and price does not (absorption).

**Test.** Three pre-stated tests on MNQ delta rebuilt from ticks 2019 to 2026: 56,636 mechanical fade signals binned by divergence score, 430,338 swing-extreme closes, and 77,740 absorption closes.

**Result.** Every divergence bin of the fade signals lost (-$1.27 to -$0.76 per MNQ after costs); top minus bottom +$0.52 plus or minus 0.29 (t 1.75), under the bar. At swing extremes divergence and absorption were followed by slightly less reversal, with the wrong sign in every period.

**Verdict.** Not supported on 3 of 3 tests; absorption is not exhaustion and argues for standing aside, not fading.

## L0204 · Relative volume gate

*gate · NQ; MNQ · Session and 5-min · closed: no edge · 2026-11*

**Idea.** Trade only when cumulative session volume, or the last five minutes, is above the same time of day over the prior 30 sessions.

**Test.** Pre-stated gate at 1.0 on 24 mechanical base strategies, 2023 onward.

**Result.** The mean difference between high and low relative volume is $0.05 a trade (cumulative) and $0.00 (5-minute); 0 of 24 strategies are positive at relative volume of 1 or more in both halves.

**Verdict.** Null.

## L0205 · Strong price snap on real ticks

*entry · NQ · Tick · closed: costs eat the edge · 2026-11 · replay engine*

![Snap entry: buy in the direction of a sharp price snap](../charts/L0205.svg)

**Idea.** Enter with a sharp price snap over a few seconds on NQ, re-scored on the real tick tape instead of zero-latency replay-engine fills.

**Test.** An overnight batch of replay runs, 2026-11-04.

**Result.** On real ticks the snap entry lost $107 a trade.

**Verdict.** The thin replay-engine pass does not survive real fills.

## L0206 · Volume pace as a filter on mechanical entries

*gate · NQ; MNQ · 15- and 60-second windows · closed: no edge · 2026-11 · replay engine*

![Volume-pace filter: take a mechanical entry only when the last 15 seconds of volume run faster than the last minute](../charts/L0206.svg)

**Idea.** Take a mechanical entry only when volume in the last 15 seconds is running faster than the last minute (pace of 1.1 or more).

**Test.** Pace measured at every stored mechanical entry on NQ, 2023-01 to 2026-11-05: 24 base lines (about 192k entries) plus 21 fade- and join-trigger lines.

**Result.** At pace of 1.1 or more the base lines still lose $0.8 to $2.7 a trade and 0 of 24 are positive in both halves; the trigger lines are 0 of 21 and with ATR of at least 15 it is 0 of 45. At the replay engine's band-join entries the gap is +$4 and +$2 a trade with a shuffle result near 50 %.

**Verdict.** Pace is not a standalone entry filter.

## L0207 · Volume pace as an entry trigger or filter

*entry · NQ; MNQ · 1-min · closed: costs eat the edge · 2026-11*

![Pace join: buy a forming 1-minute candle when volume pace and the buying share are strong](../charts/L0207.svg)

**Idea.** Join a forming 1-minute candle when volume pace and side share are strong; or use pace at entry as a filter on a library of tested strategies and on 1-minute classic setups with longer targets; or use side-pace states, bar pace and pace at longer scales.

**Test.** 883 days for the join (18 lines); 2.0 million library trades over 179 strategy settings; 1,872 days for 6 classic setups by 6 exits (132 lines); 22 side-pace lines; 18 bar-pace lines; 592,000 samples at four scales.

**Result.** Join: 0 of 18, the strongest cell is +$1.01 before costs and -$0.74 net. Library: 2 of 691 tests clear the bar against 1.9 by chance. Classics: 0 of 132, net -$1.3 to -$3 per MNQ. Side pace 0 of 22, bar pace 0 of 18. At every scale the sign of pace or delta predicts the next move within +-0.2 points.

**Verdict.** Pace is an activity gauge, not a direction signal; whatever drift exists is under the cost of trading it.

## L0208 · Zone-fade exit decomposition and failed-aggression fades

*entry · NQ; MNQ · n/a · closed: no edge · 2026-11*

**Idea.** Check whether the fade bracket throws away an edge (exit at the frozen volume-weighted moving average, wider stop, timed holds), and try fading bursts of aggression that fail to move price.

**Zones.** Not a higher-timeframe price zone. Here the zone is a distance from a moving average, measured in ATR (average true range), so it moves with price. [How zones are built](../zones.md)

**Test.** 1,393 days, 26,682 first-in-zone fades; 10 exit cells and 16 absorption cells.

**Result.** 0 of 10 and 0 of 16. Price 15 minutes after a first-in-zone fade is +0.09 +-0.34 points; the bracket hits target first 69 % and makes -$1.69 per MNQ. Absorbed bursts -$0.47 / +$0.42 against -$1.33 / -$1.05 for the control.

**Verdict.** The bracket is not discarding an edge: the entry has none. Absorption is a weak context lead only.
