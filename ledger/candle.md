# Candles and bar patterns

42 rejected ideas. Columns and units are explained in the README.

## L0104 · Mid-bar key-bar entry with next-bar gate

*entry · ES; NQ; RTY; YM · 2-min · closed: data or code error · 2026-06 · early quick simulation*

*As reported, not re-verified: 334,235 trades*

![Mid-bar key-bar entry: buy half-way through a forming bullish key bar, stay only if the next bar continues](../charts/L0104.svg)

**Idea.** Enter long in the middle of a forming bullish key bar and stay only if the next bar continues in the same direction.

**Test.** Snapshot simulation on 2-minute bars, four symbols, 334,235 trades per variant, with a target contract and runner.

**Result.** Mid-bar entry with the gate: +$65.79 a trade; without the gate +$78.88. With a fair entry at the close: -$8.53, and with the gate -$19.00 at 30 percent wins. The whole apparent profit is the half-body head start of the mid-bar price, and the gate costs $10 to $13 a trade.

**Verdict.** A simulator artifact; the exit-on-reverse gate is harmful.

## L0105 · Heikin-Ashi reversal entry

*entry · ES; NQ · 1-min · closed: no edge · 2026-07 · early quick simulation*

![Heikin-Ashi reversal: buy when the Heikin-Ashi candles turn from falling to rising](../charts/L0105.svg)

**Idea.** Enter on a Heikin-Ashi candle reversal pattern, a reversal trigger built into the bot.

**Test.** Back-tests 2020 to 2022 on ES 1-minute (about 57,000 trades across files), a 2026 simulated-account trade record, and 2019 to 2026 snapshot tests against timer-entry controls.

**Result.** ES short -$18.7 a trade at 36 percent wins (10,276 trades), ES long -$14.7 at 39 percent (9,048), tight-target 1-minute short -$8.8 at 46.5 percent (37,850); negative every year. On NQ the naked long (+$42 a trade) equals a timer-long drift control (+$35 to +$40).

**Verdict.** The candle pattern carries no entry information in any framework tested.

## L0106 · Heikin-Ashi reversal gated by 1-minute against 15-minute average stretch

*gate · NQ; ES · 1-, 2- and 3-min · closed: data or code error · 2026-07 · early quick simulation*

![Stretch gate: take a Heikin-Ashi reversal only when the 1-minute average is stretched from the 15-minute one](../charts/L0106.svg)

**Idea.** Take the Heikin-Ashi reversal only when the 1-minute volume-weighted moving average is stretched from the 15-minute one, either with the mean-reversion direction or against it; a further variant required a recent large key bar.

**Test.** Full 2019 to 2026 bar history with an exact port of the bot's pattern and timer-entry controls in the same context.

**Result.** With the stretch (mean reversion) it is harmful: -$12 to -$21 a trade, worse in the test half. Against the stretch NQ longs showed +$76 to +$80 a trade (t 5 to 7), but timer entries under the same gate made +$67.5 to +$74.2, so the candle adds nothing. The key-bar variant reduced the result. Shorts were negative in every variant.

**Verdict.** The apparent edge is long drift while the fast average is above the slow one, not the entry; stop testing the Heikin-Ashi reversal as a trigger.

## L0107 · Multi-timeframe Laguerre momentum scalps

*entry · ES; NQ; RTY; YM · 3-min entry, 1/2/3-min oscillator · closed: no edge · 2026-07 · early quick simulation*

![Momentum short: sell when the Laguerre RSI is low and falling on three timeframes](../charts/L0107.svg)

**Idea.** Three triggers: short when the Laguerre RSI is low and falling on all three timeframes with open space below (vacuum short); long in the same oversold state (bounce); and a short scalp after an upper-wick rejection candle.

**Zones.** Higher-timeframe zones: narrow price bands where the wicks of several earlier hourly candles ended at about the same price. [How zones are built](../zones.md)

**Test.** 3-minute snapshot simulation on four symbols with train and test parts, with and without a gate that requires room to the next zone.

**Result.** Vacuum short: -$15.9 a trade at 48.7 percent wins; the room gate changes nothing. Oversold bounce long: 51.1 percent wins but -$11.7 a trade. Upper-wick short scalp: about -$16 a trade at 48 percent wins; a 0.7 target with a 1.0 stop wins 56 to 58 percent and still loses $15.

**Verdict.** All null; naked candle and momentum triggers are coin flips at any target size.

## L0108 · Rapid-reversal fade on 3-minute bars

*entry · NQ; ES · 3-min · closed: no edge · 2026-07 · early quick simulation*

![Rapid-reversal fade: buy a bullish reversal bar with a long lower wick after a fast drop](../charts/L0108.svg)

**Idea.** After a fast drop, go long on a reversal trigger (bullish key bar, long lower wick, or Heikin-Ashi reversal), optionally requiring a 2 to 3 ATR drop or Laguerre RSI divergence.

**Test.** 110 data files, three triggers by three contexts, long-only fades with 1.5 / 1.5 ATR and 3 / 1.5 ATR exits.

**Result.** All triggers win 50.0 to 51.0 % at 1:1. A faster drop makes it worse: key bar +$1.7 with no drop requirement, -$2.0 after a 2 ATR drop, -$10.3 after 3 ATR. Divergence adds nothing.

**Verdict.** The reversal candle has no edge and a violent flush is continuation, not reversal.

## L0109 · Failed breakout of a swing pivot (a taught price-action method)

*entry · NQ; ES · 5-min, 1500-tick NQ, 2000-tick ES · closed: did not hold out of sample · 2026-08*

![Failed breakout: sell when a bar pokes above a swing high and closes back under it](../charts/L0109.svg)

**Idea.** When a bar pokes beyond a swing high by a fraction of ATR but closes back under it, fade short (mirror for lows), with a bar-count time exit.

**Test.** 62 ES and NQ replay windows 2018-2026 (4,918 sessions), six variants, causal fills net of $5 a round trip; repeated on tick bars.

**Result.** Every variant is negative on 62 windows; the best cell on the first 27 windows (+$23.5 a trade) flipped to -$17.0. ES with no time exit -$89.4 a trade (t -2.82). On tick bars all six variants lose $5.5 to $47.8 a trade. An apparent ES inverse (+$79.4 a trade) is index drift: both directions lose and 43 % of exits are the session-close flatten.

**Verdict.** No edge on time bars or tick bars as implemented here; the early winner was selection from noise.

## L0110 · Key-bar entry confirmed on several timeframes

*entry · NQ; ES; YM; RTY · Multi-timeframe · closed: no edge · 2026-08 · replay engine*

![Key-bar entry: buy a large-bodied bar that closes near its high when several timeframes agree](../charts/L0110.svg)

**Idea.** Enter on a key bar (a large-bodied bar closing near its extreme) when several timeframes agree.

**Test.** A batch of replay runs over 122 windows against a bracket-matched random long.

**Result.** The random long with the same 1.5 ATR stop and 3 ATR target makes +$32.33 a contract on NQ against +$15.72 for the entry; the placebo wins on every symbol and no bracket in a 6-cell grid rescues it.

**Verdict.** A random entry beats it; removed from the candidate list.

**Replay runs.** Every replay-engine run tied to this idea, computed for this edition: one contract a trade, after $3.98 a round trip, whole trade list. "Windows" is the number of contract periods in the list. See the README for the definitions. The viewer (`index.html`) shows a board and an equity curve for each row.

| Run | Market | Windows | Trades | Wins | Net P&L | $ a trade | Profit factor | Sharpe | Max drawdown | Avg win | Avg loss | Largest win | Largest loss | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Faster timeframe set (1, 3, 10 minutes), first pass | NQ | 31 | 10,265 | 34 % | +$29,420 | +$3 | 1.01 | 0.08 | -$95,038 | +$1,119 | -$576 | +$13,316 | -$16,644 | +0.23 |
| Faster timeframe set (1, 3, 10 minutes), first pass | ES | 31 | 10,500 | 33 % | +$10,360 | +$1 | 1.00 | 0.05 | -$54,127 | +$648 | -$320 | +$7,296 | -$8,579 | +0.14 |
| Faster timeframe set (1, 3, 10 minutes), first pass | YM | 30 | 9,133 | 33 % | -$28,149 | -$3 | 0.98 | -0.21 | -$78,476 | +$437 | -$224 | +$6,841 | -$5,184 | -0.60 |
| Faster timeframe set (1, 3, 10 minutes), first pass | RTY | 30 | 9,103 | 33 % | -$75,990 | -$8 | 0.94 | -0.64 | -$92,779 | +$408 | -$212 | +$6,636 | -$5,144 | -1.78 |
| Key bar agreeing on 2 of 3 timeframes, long, first pass | NQ | 31 | 10,147 | 35 % | +$121,300 | +$12 | 1.03 | 0.33 | -$73,980 | +$1,113 | -$574 | +$13,316 | -$16,929 | +0.95 |
| Key bar agreeing on 2 of 3 timeframes, long, first pass | ES | 31 | 10,508 | 33 % | +$33,866 | +$3 | 1.02 | 0.16 | -$49,610 | +$642 | -$314 | +$8,021 | -$8,691 | +0.47 |
| Key bar agreeing on 2 of 3 timeframes, long, first pass | YM | 30 | 9,176 | 34 % | -$15,240 | -$2 | 0.99 | -0.12 | -$68,528 | +$429 | -$219 | +$6,841 | -$5,184 | -0.33 |
| Key bar agreeing on 2 of 3 timeframes, long, first pass | RTY | 30 | 9,159 | 33 % | -$76,063 | -$8 | 0.94 | -0.64 | -$96,709 | +$400 | -$209 | +$6,471 | -$4,799 | -1.78 |
| Key bar agreeing on all 3 timeframes, long, first pass | NQ | 31 | 3,384 | 41 % | +$37,827 | +$11 | 1.03 | 0.16 | -$72,613 | +$1,064 | -$718 | +$11,131 | -$11,589 | +0.46 |
| Key bar agreeing on all 3 timeframes, long, first pass | ES | 31 | 3,434 | 38 % | +$8,108 | +$2 | 1.01 | 0.06 | -$39,596 | +$611 | -$377 | +$7,896 | -$6,041 | +0.18 |
| Key bar agreeing on all 3 timeframes, long, first pass | YM | 30 | 2,977 | 38 % | -$36,348 | -$12 | 0.93 | -0.44 | -$59,754 | +$428 | -$278 | +$5,531 | -$4,689 | -1.22 |
| Key bar agreeing on all 3 timeframes, long, first pass | RTY | 30 | 2,970 | 39 % | +$2,759 | +$1 | 1.01 | 0.04 | -$28,830 | +$375 | -$236 | +$6,636 | -$3,504 | +0.11 |
| Key-bar entry on NQ, stop 1.0 ATR, target 3 ATR | NQ | 31 | 10,930 | 30 % | +$53,764 | +$5 | 1.01 | 0.15 | -$82,563 | +$1,130 | -$467 | +$13,316 | -$16,929 | +0.43 |
| Key-bar entry on NQ, stop 1.0 ATR, target 6 ATR | NQ | 31 | 9,800 | 27 % | +$62,441 | +$6 | 1.02 | 0.17 | -$96,573 | +$1,314 | -$472 | +$13,316 | -$16,929 | +0.49 |
| Key-bar entry on NQ, stop 1.5 ATR, target 10 ATR | NQ | 31 | 8,569 | 30 % | +$118,225 | +$14 | 1.03 | 0.31 | -$78,202 | +$1,371 | -$578 | +$13,316 | -$16,929 | +0.88 |
| Key-bar entry on NQ, stop 1.5 ATR, target 6 ATR | NQ | 31 | 9,007 | 31 % | +$115,357 | +$13 | 1.03 | 0.31 | -$69,827 | +$1,319 | -$574 | +$13,316 | -$16,929 | +0.88 |
| Key-bar entry on NQ, stop 2.0 ATR, target 10 ATR | NQ | 31 | 7,973 | 33 % | +$149,037 | +$19 | 1.04 | 0.40 | -$95,892 | +$1,348 | -$629 | +$13,316 | -$16,564 | +1.13 |
| Key-bar entry on NQ, stop 2.0 ATR, target 3 ATR | NQ | 31 | 9,490 | 38 % | +$108,415 | +$11 | 1.03 | 0.30 | -$116,678 | +$1,069 | -$630 | +$13,316 | -$16,564 | +0.87 |
| Random long, stop 1.5 ATR, target 3 ATR, four symbols (control) | NQ | 31 | 4,088 | 45 % | +$112,250 | +$27 | 1.06 | 0.39 | -$61,424 | +$1,136 | -$881 | +$12,026 | -$18,804 | +1.11 |
| Random long, stop 1.5 ATR, target 3 ATR, four symbols (control) | ES | 31 | 4,104 | 43 % | +$78,941 | +$19 | 1.07 | 0.47 | -$33,810 | +$683 | -$484 | +$7,209 | -$7,279 | +1.34 |
| Random long, stop 1.5 ATR, target 3 ATR, four symbols (control) | YM | 30 | 3,830 | 43 % | +$20,222 | +$5 | 1.03 | 0.19 | -$30,627 | +$467 | -$348 | +$6,601 | -$4,594 | +0.52 |
| Random long, stop 1.5 ATR, target 3 ATR, four symbols (control) | RTY | 30 | 3,927 | 44 % | +$14,011 | +$4 | 1.02 | 0.15 | -$34,331 | +$411 | -$315 | +$4,821 | -$4,439 | +0.41 |


## L0111 · Key-bar wick touching an EMA

*entry · ES; NQ; RTY; YM · 2-min · closed: no edge · 2026-08*

![Wick at an average: buy when a bar's lower wick touches the EMA and is rejected](../charts/L0111.svg)

**Idea.** Enter in the direction of a rejection when a bar's wick touches the 8-, 14-, 21- or 55-period EMA (long on a lower wick, short on an upper wick), 1 ATR target with several stop sizes.

**Test.** Snapshot simulation, seven months, four symbols, ten configurations, about 305,000 long EMA21 trades.

**Result.** Every configuration is 0.9 to 2.5 points of win rate below break-even, regardless of EMA length, stop size or trend alignment. The textbook rejection bar is the worst; only the failed rejection (a bar that still closes red, taken long) is slightly above break-even at 50.9 percent on 10,110 trades, with a negative average.

**Verdict.** A bare wick at an EMA carries no directional information.

## L0112 · Key-bar, pullback and retest entry family

*entry · NQ; ES; YM; RTY · 3-min and 10-min · closed: costs eat the edge · 2026-08 · replay engine*

![One of the family: buy when a key bar ends a pullback in an up-trend](../charts/L0112.svg)

**Idea.** The bot's 15 or so untested key-bar entries: trend pullback, key-bar formation and retrace, key bar at a level, slope key bar, engulfing, bounce, tweezer, multi-timeframe key bar and another trader's framework pullback.

**Test.** Replay-engine runs of 34 variants at 3 and 10 minutes, about 1.0 million trades, scored per contract at $3.98.

**Result.** 0 survivors: essentially every entry nets -$3.7 to -$15.8 a contract at both timeframes. Every positive cell clears cost by less than 0.55 ticks a side.

**Verdict.** Null on a decisive sample; do not re-test the family.

**Replay runs.** Every replay-engine run tied to this idea, computed for this edition: one contract a trade, after $3.98 a round trip, whole trade list. "Windows" is the number of contract periods in the list. See the README for the definitions. The viewer (`index.html`) shows a board and an equity curve for each row.

| Run | Market | Windows | Trades | Wins | Net P&L | $ a trade | Profit factor | Sharpe | Max drawdown | Avg win | Avg loss | Largest win | Largest loss | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Any key bar entry, 10-minute bars | NQ | 31 | 2,585 | 47 % | -$4,633 | -$2 | 0.99 | -0.07 | -$30,936 | +$417 | -$370 | +$2,256 | -$739 | -0.19 |
| Any key bar entry, 10-minute bars | ES | 31 | 2,401 | 49 % | -$4,806 | -$2 | 0.98 | -0.12 | -$17,052 | +$244 | -$240 | +$1,746 | -$416 | -0.35 |
| Any key bar entry, 10-minute bars | YM | 30 | 2,204 | 48 % | -$11,532 | -$5 | 0.94 | -0.51 | -$12,710 | +$157 | -$155 | +$731 | -$389 | -1.42 |
| Any key bar entry, 10-minute bars | RTY | 30 | 2,531 | 48 % | -$23,918 | -$9 | 0.89 | -0.92 | -$27,306 | +$156 | -$164 | +$616 | -$469 | -2.57 |
| Any key bar entry, 3-minute bars | NQ | 30 | 8,203 | 46 % | -$88,318 | -$11 | 0.92 | -1.09 | -$96,452 | +$265 | -$250 | +$1,541 | -$734 | -3.11 |
| Any key bar entry, 3-minute bars | ES | 30 | 6,030 | 48 % | -$65,024 | -$11 | 0.89 | -1.43 | -$65,598 | +$174 | -$183 | +$1,571 | -$416 | -4.10 |
| Any key bar entry, 3-minute bars | YM | 29 | 6,646 | 47 % | -$64,896 | -$10 | 0.84 | -2.10 | -$66,772 | +$106 | -$112 | +$1,886 | -$274 | -5.93 |
| Any key bar entry, 3-minute bars | RTY | 28 | 5,401 | 48 % | -$56,671 | -$10 | 0.82 | -2.16 | -$57,364 | +$104 | -$114 | +$726 | -$439 | -6.03 |
| Bounce entry, 10-minute bars | NQ | 31 | 338 | 43 % | -$2,875 | -$9 | 0.95 | -0.13 | -$8,469 | +$381 | -$297 | +$1,686 | -$1,044 | -0.37 |
| Bounce entry, 10-minute bars | ES | 31 | 287 | 40 % | -$3,767 | -$13 | 0.88 | -0.31 | -$10,657 | +$230 | -$178 | +$1,184 | -$679 | -0.88 |
| Bounce entry, 10-minute bars | YM | 30 | 276 | 38 % | -$6,658 | -$24 | 0.72 | -0.73 | -$8,097 | +$163 | -$141 | +$1,111 | -$1,174 | -2.03 |
| Bounce entry, 10-minute bars | RTY | 30 | 287 | 40 % | -$3,467 | -$12 | 0.83 | -0.48 | -$5,633 | +$150 | -$121 | +$586 | -$624 | -1.34 |
| Bounce entry, 3-minute bars | NQ | 30 | 805 | 39 % | -$17,674 | -$22 | 0.78 | -0.92 | -$17,830 | +$196 | -$161 | +$1,701 | -$2,209 | -2.63 |
| Bounce entry, 3-minute bars | ES | 30 | 671 | 40 % | -$3,546 | -$5 | 0.91 | -0.31 | -$9,033 | +$140 | -$102 | +$909 | -$1,354 | -0.87 |
| Bounce entry, 3-minute bars | YM | 29 | 718 | 37 % | -$11,373 | -$16 | 0.65 | -1.52 | -$12,023 | +$80 | -$72 | +$626 | -$944 | -4.25 |
| Bounce entry, 3-minute bars | RTY | 28 | 565 | 33 % | -$8,754 | -$15 | 0.64 | -1.32 | -$8,930 | +$84 | -$65 | +$586 | -$699 | -3.71 |
| Engulfing bar entry, 10-minute bars | NQ | 31 | 1,451 | 41 % | -$24,605 | -$17 | 0.90 | -0.56 | -$36,000 | +$367 | -$281 | +$2,391 | -$1,609 | -1.59 |
| Engulfing bar entry, 10-minute bars | ES | 31 | 1,416 | 39 % | -$811 | -$1 | 0.99 | -0.03 | -$11,530 | +$241 | -$152 | +$2,821 | -$679 | -0.09 |
| Engulfing bar entry, 10-minute bars | YM | 30 | 1,257 | 40 % | -$15,058 | -$12 | 0.83 | -0.89 | -$17,931 | +$152 | -$120 | +$1,766 | -$1,174 | -2.48 |
| Engulfing bar entry, 10-minute bars | RTY | 30 | 1,251 | 37 % | -$18,729 | -$15 | 0.78 | -1.22 | -$20,115 | +$145 | -$109 | +$1,556 | -$624 | -3.41 |
| Engulfing bar entry, 3-minute bars | NQ | 30 | 3,831 | 41 % | -$40,787 | -$11 | 0.88 | -1.01 | -$42,233 | +$191 | -$151 | +$2,391 | -$2,209 | -2.88 |
| Engulfing bar entry, 3-minute bars | ES | 30 | 3,363 | 38 % | -$18,797 | -$6 | 0.90 | -0.77 | -$20,438 | +$130 | -$89 | +$2,821 | -$1,354 | -2.19 |
| Engulfing bar entry, 3-minute bars | YM | 29 | 3,216 | 38 % | -$30,365 | -$9 | 0.76 | -2.15 | -$31,867 | +$79 | -$64 | +$626 | -$944 | -6.00 |
| Engulfing bar entry, 3-minute bars | RTY | 28 | 2,516 | 36 % | -$24,304 | -$10 | 0.75 | -2.03 | -$24,860 | +$78 | -$60 | +$586 | -$699 | -5.68 |
| Framework pullback long, 10-minute bars | NQ | 31 | 1,180 | 36 % | +$154 | $0 | 1.00 | 0.00 | -$17,559 | +$517 | -$293 | +$1,746 | -$704 | +0.01 |
| Framework pullback long, 10-minute bars | ES | 31 | 1,226 | 38 % | +$12,746 | +$10 | 1.09 | 0.43 | -$6,764 | +$324 | -$182 | +$1,034 | -$404 | +1.24 |
| Framework pullback long, 10-minute bars | YM | 30 | 815 | 36 % | -$3,064 | -$4 | 0.95 | -0.22 | -$8,204 | +$212 | -$123 | +$621 | -$254 | -0.59 |
| Framework pullback long, 10-minute bars | RTY | 30 | 1,384 | 37 % | -$718 | -$1 | 0.99 | -0.03 | -$10,093 | +$220 | -$131 | +$751 | -$434 | -0.09 |
| Framework pullback long, 3-minute bars | NQ | 30 | 10,250 | 33 % | -$3,900 | $0 | 1.00 | -0.03 | -$50,495 | +$458 | -$230 | +$2,806 | -$714 | -0.10 |
| Framework pullback long, 3-minute bars | ES | 30 | 8,936 | 32 % | -$37,328 | -$4 | 0.96 | -0.57 | -$39,050 | +$284 | -$142 | +$984 | -$404 | -1.63 |
| Framework pullback long, 3-minute bars | YM | 29 | 7,659 | 33 % | -$24,728 | -$3 | 0.95 | -0.64 | -$41,388 | +$191 | -$100 | +$786 | -$269 | -1.74 |
| Framework pullback long, 3-minute bars | RTY | 28 | 8,807 | 32 % | -$65,642 | -$7 | 0.88 | -1.66 | -$66,710 | +$164 | -$89 | +$791 | -$789 | -4.51 |
| Key bar at a level, 10-minute bars | NQ | 31 | 5,809 | 47 % | -$19,925 | -$3 | 0.98 | -0.20 | -$45,927 | +$408 | -$366 | +$2,256 | -$739 | -0.58 |
| Key bar at a level, 10-minute bars | ES | 31 | 5,444 | 49 % | -$16,167 | -$3 | 0.98 | -0.28 | -$39,554 | +$237 | -$236 | +$1,746 | -$416 | -0.81 |
| Key bar at a level, 10-minute bars | YM | 30 | 4,886 | 48 % | -$29,561 | -$6 | 0.93 | -0.86 | -$32,755 | +$158 | -$155 | +$731 | -$389 | -2.42 |
| Key bar at a level, 10-minute bars | RTY | 30 | 5,448 | 48 % | -$58,023 | -$11 | 0.88 | -1.55 | -$59,783 | +$158 | -$163 | +$851 | -$469 | -4.31 |
| Key bar at a level, 3-minute bars | NQ | 30 | 18,341 | 47 % | -$194,057 | -$11 | 0.92 | -1.66 | -$204,329 | +$257 | -$246 | +$2,946 | -$794 | -4.74 |
| Key bar at a level, 3-minute bars | ES | 30 | 13,454 | 49 % | -$137,897 | -$10 | 0.89 | -2.03 | -$138,030 | +$172 | -$183 | +$1,571 | -$416 | -5.81 |
| Key bar at a level, 3-minute bars | YM | 29 | 14,919 | 48 % | -$126,173 | -$8 | 0.86 | -2.83 | -$127,734 | +$106 | -$112 | +$1,886 | -$339 | -7.98 |
| Key bar at a level, 3-minute bars | RTY | 28 | 11,961 | 47 % | -$131,395 | -$11 | 0.81 | -3.30 | -$132,528 | +$102 | -$112 | +$726 | -$439 | -9.23 |
| Key-bar formation entry, 10-minute bars | NQ | 31 | 5,808 | 59 % | -$73,746 | -$13 | 0.85 | -1.29 | -$83,181 | +$128 | -$211 | +$3,146 | -$1,339 | -3.68 |
| Key-bar formation entry, 10-minute bars | ES | 31 | 5,612 | 56 % | -$78,898 | -$14 | 0.75 | -2.36 | -$81,408 | +$77 | -$129 | +$1,034 | -$704 | -6.77 |
| Key-bar formation entry, 10-minute bars | YM | 30 | 4,649 | 56 % | -$44,488 | -$10 | 0.75 | -2.21 | -$47,499 | +$52 | -$88 | +$746 | -$679 | -6.20 |
| Key-bar formation entry, 10-minute bars | RTY | 30 | 6,235 | 54 % | -$55,520 | -$9 | 0.75 | -2.45 | -$59,113 | +$49 | -$75 | +$536 | -$529 | -6.82 |
| Key-bar formation entry, 3-minute bars | NQ | 30 | 21,716 | 58 % | -$234,465 | -$11 | 0.79 | -3.52 | -$236,402 | +$70 | -$120 | +$1,881 | -$1,319 | -10.10 |
| Key-bar formation entry, 3-minute bars | ES | 30 | 20,583 | 50 % | -$253,095 | -$12 | 0.65 | -6.25 | -$253,879 | +$45 | -$71 | +$1,271 | -$604 | -18.13 |
| Key-bar formation entry, 3-minute bars | YM | 29 | 17,972 | 52 % | -$158,874 | -$9 | 0.63 | -6.25 | -$158,874 | +$29 | -$50 | +$731 | -$404 | -17.62 |
| Key-bar formation entry, 3-minute bars | RTY | 28 | 16,622 | 49 % | -$147,566 | -$9 | 0.62 | -5.85 | -$147,797 | +$29 | -$45 | +$611 | -$484 | -16.45 |
| Key-bar retrace entry, 10-minute bars | NQ | 31 | 3,000 | 48 % | -$50,415 | -$17 | 0.84 | -1.33 | -$53,531 | +$182 | -$200 | +$881 | -$799 | -3.82 |
| Key-bar retrace entry, 10-minute bars | ES | 31 | 3,343 | 48 % | -$29,793 | -$9 | 0.85 | -1.23 | -$30,580 | +$105 | -$116 | +$984 | -$404 | -3.52 |
| Key-bar retrace entry, 10-minute bars | YM | 30 | 3,236 | 48 % | -$29,749 | -$9 | 0.78 | -1.98 | -$30,648 | +$69 | -$81 | +$446 | -$399 | -5.56 |
| Key-bar retrace entry, 10-minute bars | RTY | 30 | 4,491 | 46 % | -$39,864 | -$9 | 0.81 | -1.94 | -$40,744 | +$82 | -$85 | +$441 | -$434 | -5.38 |
| Key-bar retrace entry, 3-minute bars | NQ | 30 | 13,083 | 48 % | -$188,690 | -$14 | 0.80 | -3.17 | -$189,866 | +$122 | -$141 | +$1,616 | -$689 | -9.07 |
| Key-bar retrace entry, 3-minute bars | ES | 30 | 17,365 | 48 % | -$172,150 | -$10 | 0.75 | -4.77 | -$172,522 | +$61 | -$75 | +$1,334 | -$391 | -13.82 |
| Key-bar retrace entry, 3-minute bars | YM | 29 | 16,880 | 47 % | -$171,367 | -$10 | 0.66 | -7.06 | -$171,395 | +$43 | -$57 | +$711 | -$369 | -20.03 |
| Key-bar retrace entry, 3-minute bars | RTY | 28 | 17,732 | 44 % | -$186,343 | -$11 | 0.65 | -6.66 | -$187,326 | +$44 | -$54 | +$1,061 | -$964 | -18.87 |
| Retest of a key bar at a level, 10-minute bars | NQ | 31 | 1,965 | 23 % | -$27,141 | -$14 | 0.91 | -0.45 | -$40,339 | +$624 | -$205 | +$2,876 | -$1,839 | -1.28 |
| Retest of a key bar at a level, 10-minute bars | ES | 31 | 2,032 | 25 % | -$3,475 | -$2 | 0.98 | -0.10 | -$14,892 | +$368 | -$128 | +$2,246 | -$1,079 | -0.28 |
| Retest of a key bar at a level, 10-minute bars | YM | 30 | 2,233 | 23 % | -$26,797 | -$12 | 0.85 | -0.87 | -$31,416 | +$296 | -$104 | +$2,386 | -$819 | -2.48 |
| Retest of a key bar at a level, 10-minute bars | RTY | 30 | 2,189 | 24 % | -$18,377 | -$8 | 0.87 | -0.83 | -$21,549 | +$234 | -$84 | +$1,391 | -$614 | -2.33 |
| Retest of a key bar at a level, 3-minute bars | NQ | 30 | 7,519 | 26 % | -$106,361 | -$14 | 0.88 | -1.31 | -$109,124 | +$390 | -$154 | +$3,936 | -$2,884 | -3.80 |
| Retest of a key bar at a level, 3-minute bars | ES | 30 | 7,170 | 31 % | -$67,524 | -$9 | 0.89 | -1.25 | -$73,087 | +$233 | -$120 | +$2,821 | -$1,754 | -3.63 |
| Retest of a key bar at a level, 3-minute bars | YM | 29 | 8,162 | 28 % | -$59,835 | -$7 | 0.87 | -1.60 | -$62,525 | +$170 | -$78 | +$1,766 | -$1,329 | -4.58 |
| Retest of a key bar at a level, 3-minute bars | RTY | 28 | 6,816 | 27 % | -$61,488 | -$9 | 0.82 | -2.01 | -$61,923 | +$150 | -$69 | +$1,841 | -$709 | -5.72 |
| Slope key bar on the volume-weighted average, 10-minute bars | NQ | 31 | 3,533 | 47 % | -$10,376 | -$3 | 0.98 | -0.13 | -$44,856 | +$400 | -$363 | +$2,946 | -$749 | -0.39 |
| Slope key bar on the volume-weighted average, 10-minute bars | ES | 31 | 3,104 | 48 % | -$26,141 | -$8 | 0.93 | -0.60 | -$28,172 | +$231 | -$231 | +$1,571 | -$416 | -1.73 |
| Slope key bar on the volume-weighted average, 10-minute bars | YM | 30 | 2,852 | 46 % | -$32,261 | -$11 | 0.86 | -1.22 | -$34,887 | +$154 | -$155 | +$1,461 | -$389 | -3.42 |
| Slope key bar on the volume-weighted average, 10-minute bars | RTY | 30 | 3,283 | 49 % | -$35,171 | -$11 | 0.87 | -1.18 | -$40,613 | +$150 | -$166 | +$621 | -$439 | -3.26 |
| Slope key bar on the volume-weighted average, 3-minute bars | NQ | 30 | 17,466 | 46 % | -$198,160 | -$11 | 0.91 | -1.78 | -$199,033 | +$248 | -$229 | +$1,586 | -$794 | -5.08 |
| Slope key bar on the volume-weighted average, 3-minute bars | ES | 30 | 12,541 | 48 % | -$107,113 | -$9 | 0.90 | -1.71 | -$109,293 | +$169 | -$171 | +$2,934 | -$416 | -4.90 |
| Slope key bar on the volume-weighted average, 3-minute bars | YM | 29 | 13,910 | 47 % | -$135,002 | -$10 | 0.83 | -3.33 | -$137,097 | +$103 | -$108 | +$976 | -$379 | -9.37 |
| Slope key bar on the volume-weighted average, 3-minute bars | RTY | 28 | 11,368 | 46 % | -$126,700 | -$11 | 0.80 | -3.46 | -$128,088 | +$101 | -$105 | +$836 | -$674 | -9.67 |
| Trend pullback entry, 10-minute bars | NQ | 31 | 37,157 | 35 % | -$80,855 | -$2 | 0.99 | -0.35 | -$133,437 | +$475 | -$263 | +$6,801 | -$2,814 | -0.99 |
| Trend pullback entry, 10-minute bars | ES | 31 | 35,507 | 36 % | -$55,805 | -$2 | 0.98 | -0.42 | -$63,661 | +$274 | -$158 | +$4,396 | -$491 | -1.21 |
| Trend pullback entry, 10-minute bars | YM | 30 | 35,316 | 35 % | -$187,118 | -$5 | 0.93 | -2.06 | -$190,997 | +$192 | -$112 | +$3,071 | -$3,249 | -5.83 |
| Trend pullback entry, 10-minute bars | RTY | 30 | 35,043 | 36 % | -$174,221 | -$5 | 0.92 | -2.10 | -$178,196 | +$168 | -$103 | +$1,981 | -$2,419 | -5.85 |
| Trend pullback entry, 3-minute bars | NQ | 30 | 119,900 | 34 % | -$709,227 | -$6 | 0.94 | -2.66 | -$714,278 | +$270 | -$151 | +$5,516 | -$1,469 | -7.64 |
| Trend pullback entry, 3-minute bars | ES | 30 | 106,966 | 39 % | -$595,587 | -$6 | 0.92 | -3.94 | -$596,651 | +$156 | -$107 | +$1,584 | -$504 | -11.37 |
| Trend pullback entry, 3-minute bars | YM | 29 | 113,697 | 36 % | -$671,564 | -$6 | 0.87 | -6.41 | -$671,735 | +$106 | -$69 | +$1,176 | -$754 | -18.28 |
| Trend pullback entry, 3-minute bars | RTY | 28 | 97,976 | 37 % | -$619,209 | -$6 | 0.84 | -6.97 | -$619,779 | +$94 | -$64 | +$1,411 | -$964 | -20.05 |
| Trend retest entry, 10-minute bars | NQ | 31 | 914 | 50 % | -$3,618 | -$4 | 0.98 | -0.06 | -$35,372 | +$520 | -$519 | +$3,381 | -$3,364 | -0.17 |
| Trend retest entry, 10-minute bars | ES | 31 | 930 | 50 % | -$14,001 | -$15 | 0.90 | -0.43 | -$21,318 | +$286 | -$315 | +$1,621 | -$1,841 | -1.24 |
| Trend retest entry, 10-minute bars | YM | 30 | 803 | 50 % | -$5,741 | -$7 | 0.93 | -0.27 | -$12,647 | +$203 | -$215 | +$1,186 | -$1,089 | -0.75 |
| Trend retest entry, 10-minute bars | RTY | 30 | 818 | 51 % | -$3,741 | -$5 | 0.95 | -0.22 | -$11,596 | +$170 | -$183 | +$696 | -$934 | -0.62 |
| Trend retest entry, 3-minute bars | NQ | 30 | 2,390 | 47 % | -$46,277 | -$19 | 0.87 | -0.84 | -$51,994 | +$282 | -$291 | +$1,581 | -$5,529 | -2.39 |
| Trend retest entry, 3-minute bars | ES | 30 | 2,266 | 51 % | -$39,206 | -$17 | 0.83 | -1.17 | -$41,249 | +$161 | -$204 | +$896 | -$3,754 | -3.33 |
| Trend retest entry, 3-minute bars | YM | 29 | 2,045 | 49 % | -$26,469 | -$13 | 0.80 | -1.39 | -$28,483 | +$108 | -$128 | +$656 | -$1,644 | -3.88 |
| Trend retest entry, 3-minute bars | RTY | 28 | 1,633 | 48 % | -$23,609 | -$14 | 0.77 | -1.50 | -$26,650 | +$99 | -$121 | +$696 | -$1,074 | -4.17 |
| Tweezer entry, 10-minute bars | NQ | 31 | 102 | 49 % | -$1,346 | -$13 | 0.93 | -0.11 | -$5,786 | +$364 | -$375 | +$991 | -$704 | -0.31 |
| Tweezer entry, 10-minute bars | ES | 31 | 114 | 53 % | +$1,371 | +$12 | 1.11 | 0.17 | -$1,811 | +$237 | -$238 | +$759 | -$404 | +0.48 |
| Tweezer entry, 10-minute bars | YM | 30 | 109 | 47 % | -$1,274 | -$12 | 0.86 | -0.25 | -$2,633 | +$152 | -$156 | +$576 | -$259 | -0.69 |
| Tweezer entry, 10-minute bars | RTY | 30 | 112 | 47 % | -$721 | -$6 | 0.92 | -0.14 | -$2,009 | +$167 | -$162 | +$476 | -$404 | -0.38 |
| Tweezer entry, 3-minute bars | NQ | 30 | 349 | 44 % | -$4,039 | -$12 | 0.92 | -0.24 | -$4,779 | +$293 | -$255 | +$1,296 | -$704 | -0.68 |
| Tweezer entry, 3-minute bars | ES | 30 | 280 | 45 % | -$5,889 | -$21 | 0.79 | -0.58 | -$6,848 | +$178 | -$186 | +$809 | -$391 | -1.65 |
| Tweezer entry, 3-minute bars | YM | 29 | 272 | 44 % | -$2,868 | -$11 | 0.83 | -0.45 | -$3,957 | +$120 | -$112 | +$841 | -$254 | -1.26 |
| Tweezer entry, 3-minute bars | RTY | 28 | 193 | 44 % | -$4,028 | -$21 | 0.69 | -0.80 | -$4,174 | +$107 | -$120 | +$426 | -$374 | -2.23 |


## L0113 · Two-timeframe trend agreement plus bullish key-bar pullback

*entry · ES; NQ; RTY; YM · 3-min · closed: no edge · 2026-08*

![Trend agreement plus key bar: buy a bullish key bar when two trend reads are both rising](../charts/L0113.svg)

**Idea.** Long on a 3-minute bullish key bar when ZenTrend (my open-source trend indicator) is rising on both the 3-minute and the 15-minute chart and the 3-minute reading is above the 15-minute one; equal 1.5 ATR stop and target.

**ZenTrend.** It compares how fast a short and a longer regression line are moving. The script is open source. [How it is calculated](../zentrend.md)

**Test.** 35 or more variants over 6.5 years on four symbols with a 75/25 walk-forward.

**Result.** Every variant wins 44 to 52 %. The best anchor (key-bar body touching the 21 EMA) reaches 51.2 %; adding an hour whitelist chosen on the training years makes +$48.93 a trade there and -$55.82 in the test years.

**Verdict.** Null with a fixed target; the hour filter was overfit.

## L0114 · Wick rejection after a multi-bar flush

*entry · ES; NQ; RTY; YM · 2-min · closed: no edge · 2026-08*

![Wick after a flush: buy a bar with a long lower wick after a drop of 1.5 ATR, equal stop and target](../charts/L0114.svg)

**Idea.** Long when a bar shows a lower wick of at least half an ATR after a drop of 1.5 ATR over the previous bars; equal stop and target.

**Test.** 32 configurations: parameter sweeps, level anchors, key-bar anchors and standard-deviation band stretch.

**Result.** Every win rate is between 46.2 % and 49.9 %. A bearish key bar with a big lower wick is an anti-signal (46.3 % at a low-volume node), and deeper band stretch makes it steadily worse.

**Verdict.** Candle geometry without a level carries no edge.

## L0115 · Doji candle traded in the direction of tape flow

*entry · NQ; ES · 5-min and 15-min, scalp or hold · closed: no edge · 2026-09*

![Doji with flow: buy at the close of a doji candle when tape flow points up](../charts/L0115.svg)

**Idea.** Enter on a doji candle, at its close or in the last quarter of the bar, in the direction of QQQ signed tape flow for NQ or SPY signed tape flow for ES.

**Test.** Pre-registered event study on 1-minute tape 2019-06 to 2026-05, regular hours, 32 cells against a timing placebo and a direction placebo.

**Result.** 0 of 4 pre-registered picks passed; NQ 15-minute cells lost 3 to 12 ticks after 2023 and ES was within 1.5 ticks of zero. The doji added nothing over a random same-hour bar and the flow direction added 1 to 3 ticks before 2023 and nothing after.

**Verdict.** Null; do not re-test doji or indecision candles as a trigger.

## L0116 · EMA21 key-bar pullback (wick required)

*entry · NQ; ES; YM; RTY · 2-min to 4-min, 15-min context · closed: no edge · 2026-09*

![Pullback to the 21-bar EMA: buy a key bar with a rejection wick at the average](../charts/L0116.svg)

**Idea.** Buy a pullback to the 21-bar EMA when a key bar with a rejection wick prints there, stop below the key bar, target 0.7 ATR or the key bar's top.

**Test.** Census cell of 19,645 trades, then two sweeps of 77 arms over 122 windows (272,000 trades) with matched placebos, chosen on 2018-22 and confirmed on 2023-26, and an intra-bar entry variant.

**Result.** The census cell lost $11.34 a contract; the base recipe lost $10.45 and $14.45 a contract in the two eras and was $2.5 to $4.2 worse than a random long with the same bracket. Every reclaim line, target, stop, filter and exit structure was negative, and entering on the forming key bar was worse still (0 of 12 cells).

**Verdict.** The family loses at full width regardless of geometry; do not re-test.

## L0117 · Intra-bar wick hold long

*entry · NQ; ES; YM; RTY · 3- to 15-min forming bars · closed: no edge · 2026-09*

![Intra-bar wick hold: buy a forming bar that has a big lower wick and is holding its top third](../charts/L0117.svg)

**Idea.** While a bar is still forming, buy when it has a big lower wick and price is holding the top third, before the close.

**Test.** 1-minute tape 2019-2026, forming bars at 33 to 80 % elapsed, 264 cells, against a random mid-bar long and a mirror.

**Result.** 8 of 264 cells are positive after costs and the best rule-chosen cell makes +$2.9 a contract; the median cell loses $10 to $32. One post-hoc cell (NQ 10-minute, +$39) is an island: its neighbours make -$14 to -$46 and its untouched era -$13.9.

**Verdict.** Fails standalone; beating the random mid-bar long means little because that placebo is stop-hunted.

## L0118 · Intrabar reversal key bar

*entry · NQ; ES; RTY; YM · n/a · closed: no edge · 2026-09 · replay engine*

![Intrabar reversal: enter when a forming bar flips direction before it closes](../charts/L0118.svg)

**Idea.** Enter when a forming key bar flips direction in mid-bar.

**Test.** 83,000 replay-engine trades on four instruments.

**Result.** Negative on all four: NQ -$1.50, ES -$4.78, RTY -$4.88, YM -$5.43 a contract, negative without the two best years everywhere, 0 to 3 positive years. Both directions lose, and win rates of 53 to 57 % are the trap.

**Verdict.** The entry carries no information and there is no inverse candidate.

**Replay runs.** Every replay-engine run tied to this idea, computed for this edition: one contract a trade, after $3.98 a round trip, whole trade list. "Windows" is the number of contract periods in the list. See the README for the definitions. The viewer (`index.html`) shows a board and an equity curve for each row.

| Run | Market | Windows | Trades | Wins | Net P&L | $ a trade | Profit factor | Sharpe | Max drawdown | Avg win | Avg loss | Largest win | Largest loss | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mid-bar key-bar reversal entry, 2-minute bars, four index futures | NQ | 31 | 29,130 | 54 % | -$40,027 | -$1 | 0.99 | -0.31 | -$60,036 | +$184 | -$214 | +$5,026 | -$4,909 | -0.89 |
| Mid-bar key-bar reversal entry, 2-minute bars, four index futures | ES | 31 | 24,456 | 57 % | -$125,372 | -$5 | 0.93 | -1.60 | -$134,222 | +$113 | -$162 | +$2,384 | -$4,579 | -4.59 |
| Mid-bar key-bar reversal entry, 2-minute bars, four index futures | YM | 30 | 24,016 | 57 % | -$130,859 | -$5 | 0.88 | -2.45 | -$131,398 | +$74 | -$109 | +$1,551 | -$3,159 | -6.91 |
| Mid-bar key-bar reversal entry, 2-minute bars, four index futures | RTY | 30 | 21,984 | 57 % | -$100,486 | -$5 | 0.89 | -2.34 | -$101,597 | +$65 | -$96 | +$1,041 | -$1,299 | -6.54 |


## L0119 · Key-bar midpoint flip (NQ 15-minute)

*entry · NQ; ES; YM; RTY · 15-min and 5-min · retracted: did not hold out of sample · 2026-09 · replay engine*

![Key-bar midpoint flip: buy the retest of a reclaimed bearish bar's midpoint](../charts/L0119.svg)

**Idea.** When a bearish key bar is fully reclaimed by a close above its high and its midpoint is later retested from above, buy with a limit at the midpoint, target the bar's edge.

**Test.** Replay-engine runs: 44 windows first, clean re-runs, then all 31 NQ windows with a same-depth random-limit placebo in the same pass.

**Result.** First read +$86.08 a contract (6 of 6 years, day t 3.21), later found contaminated. Clean: +$84.57 a contract against a random limit's +$48.95, but the margin is positive in only 4 of 9 years and about -$10 a contract without its two best years. YM (-$5.8) and RTY (-$3.4) do not replicate; ES is null; the 5-minute cell flips sign with fill mechanics.

**Verdict.** Withdrawn: most of the profit is what any resting limit earned from 2021 on.

**Replay runs.** Every replay-engine run tied to this idea, computed for this edition: one contract a trade, after $3.98 a round trip, whole trade list. "Windows" is the number of contract periods in the list. See the README for the definitions. The viewer (`index.html`) shows a board and an equity curve for each row.

| Run | Market | Windows | Trades | Wins | Net P&L | $ a trade | Profit factor | Sharpe | Max drawdown | Avg win | Avg loss | Largest win | Largest loss | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Base midpoint flip long, resting limit, NQ 15-minute bars | NQ | 31 | 1,531 | 51 % | +$67,527 | +$44 | 1.17 | 0.91 | -$13,851 | +$587 | -$519 | +$2,911 | -$2,514 | +2.62 |
| Midpoint flip long on YM and RTY, 15-minute bars | YM | 21 | 835 | 50 % | +$4,497 | +$5 | 1.04 | 0.24 | -$7,736 | +$257 | -$248 | +$1,176 | -$1,189 | +0.54 |
| Midpoint flip long on YM and RTY, 15-minute bars | RTY | 21 | 742 | 50 % | -$3,768 | -$5 | 0.95 | -0.23 | -$10,344 | +$216 | -$221 | +$691 | -$714 | -0.54 |
| Midpoint flip long, resting limit, 15-minute bars | NQ | 22 | 816 | 55 % | +$70,237 | +$86 | 1.30 | 1.35 | -$12,900 | +$681 | -$642 | +$2,911 | -$2,514 | +3.25 |
| Midpoint flip long, resting limit, 15-minute bars | ES | 22 | 932 | 50 % | +$16,591 | +$18 | 1.12 | 0.57 | -$10,838 | +$330 | -$296 | +$1,871 | -$1,379 | +1.36 |
| Midpoint flip long, resting limit, 5-minute bars | NQ | 22 | 4,263 | 52 % | +$61,408 | +$14 | 1.06 | 0.67 | -$37,599 | +$456 | -$466 | +$8,686 | -$2,709 | +1.59 |
| Midpoint flip long, resting limit, 5-minute bars | ES | 22 | 4,352 | 50 % | -$14,333 | -$3 | 0.97 | -0.33 | -$39,715 | +$214 | -$219 | +$5,859 | -$1,516 | -0.78 |
| Midpoint flip long, touch arming, 15-minute bars, clean re-run | NQ | 22 | 645 | 44 % | +$50,313 | +$78 | 1.31 | 1.13 | -$9,690 | +$759 | -$455 | +$3,026 | -$2,514 | +2.70 |
| Midpoint flip long, touch arming, 15-minute bars, clean re-run | ES | 22 | 801 | 38 % | -$7,163 | -$9 | 0.94 | -0.28 | -$15,905 | +$380 | -$247 | +$1,434 | -$1,054 | -0.66 |
| Midpoint flip long, touch arming, 15-minute bars, first pass | NQ | 22 | 545 | 44 % | +$43,716 | +$80 | 1.30 | 1.03 | -$9,690 | +$781 | -$476 | +$3,026 | -$2,514 | +2.46 |
| Midpoint flip long, touch arming, 15-minute bars, first pass | ES | 22 | 654 | 38 % | -$5,840 | -$9 | 0.94 | -0.27 | -$10,923 | +$362 | -$236 | +$1,434 | -$1,054 | -0.63 |
| Midpoint flip long, touch arming, 5-minute bars, clean re-run | NQ | 22 | 3,617 | 42 % | +$11,589 | +$3 | 1.02 | 0.16 | -$22,498 | +$483 | -$339 | +$9,686 | -$2,074 | +0.37 |
| Midpoint flip long, touch arming, 5-minute bars, clean re-run | ES | 22 | 3,682 | 39 % | -$30,854 | -$8 | 0.92 | -0.78 | -$40,000 | +$248 | -$170 | +$6,946 | -$1,516 | -1.85 |
| Midpoint flip long, touch arming, 5-minute bars, first pass | NQ | 22 | 3,102 | 42 % | +$13,989 | +$5 | 1.02 | 0.20 | -$16,165 | +$497 | -$348 | +$9,686 | -$2,074 | +0.47 |
| Midpoint flip long, touch arming, 5-minute bars, first pass | ES | 22 | 2,964 | 38 % | -$31,834 | -$11 | 0.89 | -0.91 | -$38,246 | +$235 | -$164 | +$6,946 | -$1,516 | -2.16 |
| Midpoint flip long, touch arming, NQ 15-minute bars | NQ | 31 | 973 | 42 % | +$48,882 | +$50 | 1.22 | 0.84 | -$9,836 | +$657 | -$388 | +$3,026 | -$2,514 | +2.39 |
| Midpoint flip, fixed 2 ATR target 1 ATR stop, 15-minute, clean re-run | NQ | 22 | 920 | 38 % | +$17,613 | +$19 | 1.05 | 0.27 | -$33,670 | +$997 | -$579 | +$6,691 | -$2,119 | +0.63 |
| Midpoint flip, fixed 2 ATR target 1 ATR stop, 15-minute, clean re-run | ES | 22 | 1,120 | 36 % | +$27,042 | +$24 | 1.13 | 0.64 | -$13,082 | +$586 | -$295 | +$3,334 | -$2,016 | +1.52 |
| Midpoint flip, fixed 2 ATR target 1 ATR stop, 15-minute, clean re-run | YM | 21 | 879 | 37 % | +$6,032 | +$7 | 1.05 | 0.25 | -$9,535 | +$392 | -$220 | +$1,971 | -$1,384 | +0.57 |
| Midpoint flip, fixed 2 ATR target 1 ATR stop, 15-minute, clean re-run | RTY | 21 | 802 | 35 % | -$11,822 | -$15 | 0.89 | -0.61 | -$16,355 | +$324 | -$201 | +$1,286 | -$739 | -1.40 |
| Midpoint flip, fixed 2 ATR target 1 ATR stop, 15-minute, first pass | NQ | 22 | 884 | 38 % | +$22,677 | +$26 | 1.07 | 0.36 | -$33,670 | +$983 | -$567 | +$6,691 | -$2,119 | +0.85 |
| Midpoint flip, fixed 2 ATR target 1 ATR stop, 15-minute, first pass | ES | 22 | 808 | 36 % | +$14,709 | +$18 | 1.10 | 0.41 | -$12,506 | +$559 | -$283 | +$3,334 | -$2,016 | +0.97 |
| Midpoint flip, fixed 2 ATR target 1 ATR stop, 15-minute, first pass | YM | 21 | 532 | 36 % | -$1,727 | -$3 | 0.98 | -0.10 | -$9,662 | +$357 | -$208 | +$1,971 | -$1,384 | -0.22 |
| Midpoint flip, fixed 2 ATR target 1 ATR stop, 15-minute, first pass | RTY | 21 | 688 | 35 % | -$12,253 | -$18 | 0.87 | -0.68 | -$13,236 | +$334 | -$204 | +$1,286 | -$739 | -1.57 |
| Midpoint flip, fixed 2 ATR target 1 ATR stop, 5-minute, clean re-run | NQ | 22 | 4,082 | 36 % | +$41,919 | +$10 | 1.03 | 0.33 | -$53,343 | +$910 | -$485 | +$7,771 | -$2,204 | +0.79 |
| Midpoint flip, fixed 2 ATR target 1 ATR stop, 5-minute, clean re-run | ES | 22 | 4,309 | 34 % | -$8,675 | -$2 | 0.99 | -0.13 | -$57,872 | +$479 | -$244 | +$4,459 | -$2,166 | -0.32 |
| Midpoint flip, fixed 2 ATR target 1 ATR stop, 5-minute, clean re-run | YM | 21 | 3,618 | 35 % | -$31,065 | -$9 | 0.93 | -0.81 | -$39,710 | +$333 | -$189 | +$2,071 | -$1,479 | -1.88 |
| Midpoint flip, fixed 2 ATR target 1 ATR stop, 5-minute, clean re-run | RTY | 21 | 3,442 | 35 % | -$24,634 | -$7 | 0.94 | -0.69 | -$30,964 | +$296 | -$171 | +$1,211 | -$564 | -1.59 |
| Midpoint flip, fixed 2 ATR target 1 ATR stop, 5-minute, first pass | NQ | 22 | 3,888 | 36 % | +$46,121 | +$12 | 1.04 | 0.38 | -$50,504 | +$894 | -$473 | +$7,771 | -$2,204 | +0.91 |
| Midpoint flip, fixed 2 ATR target 1 ATR stop, 5-minute, first pass | ES | 22 | 3,046 | 33 % | -$8,273 | -$3 | 0.98 | -0.15 | -$38,979 | +$466 | -$238 | +$4,459 | -$2,166 | -0.36 |
| Midpoint flip, fixed 2 ATR target 1 ATR stop, 5-minute, first pass | YM | 21 | 2,217 | 34 % | -$15,539 | -$7 | 0.94 | -0.54 | -$30,648 | +$330 | -$183 | +$2,071 | -$1,479 | -1.22 |
| Midpoint flip, fixed 2 ATR target 1 ATR stop, 5-minute, first pass | RTY | 21 | 2,906 | 35 % | -$24,581 | -$8 | 0.93 | -0.74 | -$30,208 | +$301 | -$174 | +$1,211 | -$564 | -1.71 |
| Midpoint flip, key-bar-edge target, four index futures, 15-minute, clean re-run | NQ | 22 | 1,012 | 54 % | +$70,822 | +$70 | 1.24 | 1.27 | -$13,851 | +$672 | -$627 | +$2,911 | -$2,514 | +3.04 |
| Midpoint flip, key-bar-edge target, four index futures, 15-minute, clean re-run | ES | 22 | 1,219 | 50 % | +$26,498 | +$22 | 1.14 | 0.78 | -$10,986 | +$343 | -$307 | +$1,871 | -$1,379 | +1.86 |
| Midpoint flip, key-bar-edge target, four index futures, 15-minute, clean re-run | YM | 21 | 948 | 49 % | +$782 | +$1 | 1.01 | 0.04 | -$8,479 | +$257 | -$248 | +$1,176 | -$1,189 | +0.09 |
| Midpoint flip, key-bar-edge target, four index futures, 15-minute, clean re-run | RTY | 21 | 878 | 49 % | -$4,139 | -$5 | 0.96 | -0.23 | -$11,310 | +$226 | -$226 | +$691 | -$729 | -0.52 |
| Midpoint flip, key-bar-edge target, four index futures, 15-minute, first pass | NQ | 22 | 970 | 53 % | +$59,909 | +$62 | 1.21 | 1.12 | -$13,851 | +$655 | -$618 | +$2,911 | -$2,514 | +2.68 |
| Midpoint flip, key-bar-edge target, four index futures, 15-minute, first pass | ES | 22 | 878 | 49 % | +$12,193 | +$14 | 1.09 | 0.43 | -$11,707 | +$331 | -$294 | +$1,871 | -$1,379 | +1.03 |
| Midpoint flip, key-bar-edge target, four index futures, 15-minute, first pass | YM | 21 | 583 | 48 % | -$3,390 | -$6 | 0.95 | -0.23 | -$7,736 | +$238 | -$231 | +$911 | -$1,189 | -0.53 |
| Midpoint flip, key-bar-edge target, four index futures, 15-minute, first pass | RTY | 21 | 752 | 49 % | -$2,568 | -$3 | 0.97 | -0.15 | -$8,992 | +$233 | -$228 | +$691 | -$729 | -0.35 |
| Midpoint flip, key-bar-edge target, four index futures, 5-minute, clean re-run | NQ | 22 | 5,513 | 52 % | +$82,188 | +$15 | 1.07 | 0.83 | -$41,838 | +$443 | -$454 | +$8,686 | -$2,709 | +1.98 |
| Midpoint flip, key-bar-edge target, four index futures, 5-minute, clean re-run | ES | 22 | 5,615 | 50 % | -$14,060 | -$3 | 0.98 | -0.28 | -$52,773 | +$221 | -$225 | +$5,859 | -$1,516 | -0.66 |
| Midpoint flip, key-bar-edge target, four index futures, 5-minute, clean re-run | YM | 21 | 4,777 | 50 % | -$51,927 | -$11 | 0.87 | -1.75 | -$55,676 | +$152 | -$173 | +$1,716 | -$1,054 | -4.04 |
| Midpoint flip, key-bar-edge target, four index futures, 5-minute, clean re-run | RTY | 21 | 4,610 | 51 % | -$13,928 | -$3 | 0.96 | -0.54 | -$21,436 | +$144 | -$157 | +$861 | -$724 | -1.25 |
| Midpoint flip, key-bar-edge target, four index futures, 5-minute, first pass | NQ | 22 | 5,243 | 52 % | +$86,418 | +$16 | 1.08 | 0.91 | -$41,838 | +$435 | -$445 | +$8,686 | -$2,709 | +2.17 |
| Midpoint flip, key-bar-edge target, four index futures, 5-minute, first pass | ES | 22 | 3,950 | 50 % | -$12,196 | -$3 | 0.97 | -0.29 | -$42,764 | +$215 | -$219 | +$5,859 | -$1,516 | -0.68 |
| Midpoint flip, key-bar-edge target, four index futures, 5-minute, first pass | YM | 21 | 2,964 | 50 % | -$27,597 | -$9 | 0.89 | -1.21 | -$34,597 | +$148 | -$165 | +$1,716 | -$1,054 | -2.73 |
| Midpoint flip, key-bar-edge target, four index futures, 5-minute, first pass | RTY | 21 | 3,878 | 51 % | -$18,614 | -$5 | 0.94 | -0.78 | -$22,377 | +$145 | -$160 | +$861 | -$724 | -1.79 |
| Midpoint flip, level expires after 120 bars, NQ 15-minute | NQ | 31 | 3,069 | 52 % | +$67,895 | +$22 | 1.08 | 0.64 | -$26,386 | +$575 | -$575 | +$2,781 | -$5,159 | +1.84 |
| Midpoint flip, level expires after 30 bars, NQ 15-minute | NQ | 31 | 1,511 | 51 % | +$65,941 | +$44 | 1.17 | 0.89 | -$13,851 | +$590 | -$521 | +$2,911 | -$2,514 | +2.56 |
| Midpoint flip, minimum wait of one bar, NQ 15-minute | NQ | 31 | 1,531 | 51 % | +$67,527 | +$44 | 1.17 | 0.91 | -$13,851 | +$587 | -$519 | +$2,911 | -$2,514 | +2.62 |
| Midpoint flip, stop 0.25 ATR beyond the bar, NQ 15-minute | NQ | 31 | 1,520 | 53 % | +$64,700 | +$43 | 1.16 | 0.84 | -$15,556 | +$582 | -$568 | +$2,911 | -$2,709 | +2.42 |
| Midpoint flip, stop 0.5 ATR beyond the bar, NQ 15-minute | NQ | 31 | 1,492 | 56 % | +$57,377 | +$38 | 1.14 | 0.70 | -$18,261 | +$571 | -$654 | +$2,911 | -$3,194 | +2.00 |
| Midpoint flip, target 1.5 times the bar edge distance | NQ | 31 | 1,423 | 44 % | +$64,861 | +$46 | 1.15 | 0.74 | -$21,889 | +$785 | -$530 | +$4,211 | -$2,514 | +2.13 |
| Midpoint flip, target half way to the bar edge | NQ | 31 | 1,659 | 64 % | +$34,452 | +$21 | 1.11 | 0.64 | -$13,235 | +$316 | -$505 | +$2,351 | -$2,514 | +1.83 |
| Midpoint limit, resting arming, flip and retest together, 15-minute bars | NQ | 22 | 1,860 | 52 % | +$73,802 | +$40 | 1.12 | 0.85 | -$27,286 | +$732 | -$716 | +$2,911 | -$2,884 | +2.02 |
| Midpoint limit, resting arming, flip and retest together, 15-minute bars | ES | 22 | 1,945 | 50 % | +$12,059 | +$6 | 1.04 | 0.27 | -$17,006 | +$353 | -$338 | +$4,346 | -$1,866 | +0.64 |
| Midpoint limit, resting arming, flip and retest together, 5-minute bars | NQ | 22 | 7,449 | 52 % | +$86,968 | +$12 | 1.05 | 0.73 | -$36,702 | +$467 | -$478 | +$8,686 | -$4,169 | +1.73 |
| Midpoint limit, resting arming, flip and retest together, 5-minute bars | ES | 22 | 7,391 | 50 % | -$27,791 | -$4 | 0.97 | -0.44 | -$49,425 | +$228 | -$231 | +$5,859 | -$1,654 | -1.04 |
| Midpoint limit, touch arming, flip and retest together, 15-minute bars | NQ | 22 | 1,475 | 44 % | +$69,994 | +$47 | 1.14 | 0.88 | -$33,182 | +$852 | -$595 | +$3,266 | -$2,949 | +2.10 |
| Midpoint limit, touch arming, flip and retest together, 15-minute bars | ES | 22 | 1,574 | 40 % | -$11,352 | -$7 | 0.96 | -0.30 | -$20,630 | +$406 | -$285 | +$2,496 | -$1,866 | -0.70 |
| Midpoint limit, touch arming, flip and retest together, 5-minute bars | NQ | 22 | 5,516 | 42 % | -$13,024 | -$2 | 0.99 | -0.14 | -$66,900 | +$507 | -$374 | +$6,166 | -$4,584 | -0.33 |
| Midpoint limit, touch arming, flip and retest together, 5-minute bars | ES | 22 | 5,404 | 41 % | -$54,120 | -$10 | 0.91 | -1.17 | -$59,271 | +$247 | -$186 | +$4,621 | -$2,929 | -2.78 |
| Random limit at 0.5 ATR depth, same bracket, 15-minute bars (control) | NQ | 22 | 476 | 60 % | +$18,426 | +$39 | 1.21 | 0.75 | -$8,973 | +$374 | -$465 | +$1,316 | -$1,844 | +1.78 |
| Random limit at 0.5 ATR depth, same bracket, 15-minute bars (control) | ES | 22 | 469 | 58 % | +$9,746 | +$21 | 1.21 | 0.78 | -$2,638 | +$203 | -$233 | +$771 | -$704 | +1.85 |
| Random limit at 0.5 ATR depth, same bracket, 5-minute bars (control) | NQ | 22 | 1,061 | 55 % | -$17,198 | -$16 | 0.89 | -0.66 | -$20,568 | +$250 | -$339 | +$946 | -$1,959 | -1.57 |
| Random limit at 0.5 ATR depth, same bracket, 5-minute bars (control) | ES | 22 | 1,080 | 54 % | -$8,811 | -$8 | 0.90 | -0.62 | -$9,940 | +$136 | -$181 | +$609 | -$966 | -1.48 |
| Random limit placebo on YM and RTY, 15-minute bars (control) | YM | 21 | 406 | 57 % | +$2,939 | +$7 | 1.10 | 0.38 | -$2,976 | +$139 | -$171 | +$331 | -$454 | +0.87 |
| Random limit placebo on YM and RTY, 15-minute bars (control) | RTY | 21 | 408 | 53 % | -$3,729 | -$9 | 0.88 | -0.52 | -$5,687 | +$124 | -$162 | +$286 | -$379 | -1.20 |
| Random limit placebo with 1.0 ATR stop, NQ 15-minute (control) | NQ | 31 | 557 | 65 % | +$17,268 | +$31 | 1.17 | 0.54 | -$5,761 | +$324 | -$522 | +$946 | -$1,954 | +1.55 |
| Random limit placebo, four index futures, 15-minute bars, clean re-run (control) | NQ | 22 | 379 | 62 % | +$25,182 | +$66 | 1.39 | 1.18 | -$4,947 | +$386 | -$443 | +$1,176 | -$1,829 | +2.81 |
| Random limit placebo, four index futures, 15-minute bars, clean re-run (control) | ES | 22 | 381 | 59 % | +$11,496 | +$30 | 1.34 | 1.06 | -$2,211 | +$201 | -$219 | +$771 | -$541 | +2.51 |
| Random limit placebo, four index futures, 15-minute bars, clean re-run (control) | YM | 21 | 352 | 58 % | +$2,379 | +$7 | 1.10 | 0.34 | -$2,871 | +$134 | -$166 | +$331 | -$384 | +0.78 |
| Random limit placebo, four index futures, 15-minute bars, clean re-run (control) | RTY | 21 | 346 | 54 % | -$1,437 | -$4 | 0.94 | -0.23 | -$4,572 | +$123 | -$155 | +$271 | -$379 | -0.52 |
| Random limit placebo, four index futures, 15-minute bars, first pass (control) | NQ | 22 | 395 | 62 % | +$27,993 | +$71 | 1.41 | 1.25 | -$4,947 | +$399 | -$453 | +$1,191 | -$1,829 | +2.97 |
| Random limit placebo, four index futures, 15-minute bars, first pass (control) | ES | 22 | 487 | 58 % | +$6,149 | +$13 | 1.13 | 0.47 | -$4,514 | +$195 | -$242 | +$546 | -$1,079 | +1.12 |
| Random limit placebo, four index futures, 15-minute bars, first pass (control) | YM | 21 | 487 | 60 % | +$7,487 | +$15 | 1.22 | 0.87 | -$2,866 | +$140 | -$174 | +$371 | -$454 | +2.01 |
| Random limit placebo, four index futures, 15-minute bars, first pass (control) | RTY | 21 | 396 | 53 % | -$3,166 | -$8 | 0.89 | -0.46 | -$7,453 | +$122 | -$157 | +$391 | -$379 | -1.05 |
| Random limit placebo, four index futures, 5-minute bars, clean re-run (control) | NQ | 22 | 829 | 54 % | -$19,119 | -$23 | 0.86 | -0.81 | -$23,683 | +$259 | -$355 | +$946 | -$1,959 | -1.91 |
| Random limit placebo, four index futures, 5-minute bars, clean re-run (control) | ES | 22 | 831 | 51 % | -$12,570 | -$15 | 0.82 | -1.02 | -$13,529 | +$137 | -$176 | +$609 | -$966 | -2.42 |
| Random limit placebo, four index futures, 5-minute bars, clean re-run (control) | YM | 21 | 782 | 56 % | -$1,897 | -$2 | 0.96 | -0.24 | -$6,471 | +$95 | -$128 | +$601 | -$419 | -0.54 |
| Random limit placebo, four index futures, 5-minute bars, clean re-run (control) | RTY | 21 | 779 | 55 % | -$4,730 | -$6 | 0.89 | -0.64 | -$6,506 | +$88 | -$121 | +$246 | -$419 | -1.48 |
| Random limit placebo, four index futures, 5-minute bars, first pass (control) | NQ | 22 | 869 | 53 % | -$21,059 | -$24 | 0.85 | -0.85 | -$25,622 | +$267 | -$357 | +$946 | -$1,959 | -2.03 |
| Random limit placebo, four index futures, 5-minute bars, first pass (control) | ES | 22 | 1,092 | 52 % | -$14,271 | -$13 | 0.85 | -1.00 | -$15,230 | +$137 | -$178 | +$609 | -$966 | -2.37 |
| Random limit placebo, four index futures, 5-minute bars, first pass (control) | YM | 21 | 1,127 | 55 % | -$6,270 | -$6 | 0.91 | -0.63 | -$7,548 | +$97 | -$132 | +$601 | -$419 | -1.46 |
| Random limit placebo, four index futures, 5-minute bars, first pass (control) | RTY | 21 | 917 | 54 % | -$6,670 | -$7 | 0.87 | -0.83 | -$9,256 | +$88 | -$120 | +$246 | -$419 | -1.91 |
| Same-depth random limit placebo, base bracket, NQ 15-minute (control) | NQ | 31 | 562 | 59 % | +$22,198 | +$39 | 1.25 | 0.78 | -$5,303 | +$334 | -$388 | +$1,176 | -$1,829 | +2.23 |


## L0120 · The 2024 EMA key-bar bot recipe

*entry · NQ; ES; RTY · 4-, 5- and 15-min · closed: no edge · 2026-09 · replay engine*

![EMA key-bar recipe: a key bar closes back above the 21-bar EMA, then a limit buy a quarter of the way into its body](../charts/L0120.svg)

**Idea.** A bot recipe from 2024: a key bar reclaiming the 21-bar EMA with the 8-bar EMA above it and a rising Hull average, limit entry a quarter of the way into the bar's body, stop at the bar's low, small first target.

**Test.** Archived builds replayed against the 2024 simulated accounts (fidelity), then the recipe matched against a placebo on the current replay engine's holdout.

**Result.** Fidelity failed 4 of 4 because the archived exit keyed its cooldown to the wrong bar series. On the current replay engine the matched EMA entry makes -$41.17 against +$105.68 for the placebo, with every interval spanning zero; native samples are tiny.

**Verdict.** A different recipe from the EMA 8/21 nulls, but no candidate.

## L0121 · Wipeout candle entry

*entry · NQ; ES · 5-min and 15-min · closed: no edge · 2026-09*

![Wipeout candle: enter on a single bar that erases the move of the bars before it](../charts/L0121.svg)

**Idea.** Enter on a wipeout candle, a single bar that erases the prior bars' move, using the bot's original definition.

**Test.** 8 cells on NQ and ES against the strongest market-entry placebo.

**Result.** Below placebo at 5 minutes; NQ 15-minute long +0.40 tick; ES nothing.

**Verdict.** No edge.

## L0122 · 15-minute wicked key bar: wick-midpoint retest

*entry · NQ; ES; YM; RTY · 15-min bar, 1- and 5-min trigger · closed: no edge · 2026-10*

![Wick-midpoint retest: buy when price comes back to the middle of a key bar's wick and turns up](../charts/L0122.svg)

**Idea.** After a 15-minute key bar with a wick of at least a quarter of its range, wait for a retest of the wick's midpoint and enter when the 1-minute volume-weighted average curls back, stop two ticks past the wick tip; later versions tried eight confirmation triggers, moving-average and flow exits, and volume backgrounds.

**Test.** About 450 cells on NQ and ES (replication on YM and RTY) against random-curl controls, plus a bare event study on four symbols.

**Result.** Primary NQ long -$59 and ES long -$31 a trade; the curl entry is worse than a plain limit at the midpoint, which is about zero. 0 of 32, 0 of 240 and 0 of 136 cells pass in the follow-ups; the frozen best cell made NQ +$13 (t 0.5), ES -$16, YM -$23, RTY -$25. After the bar the forward move is zero and the midpoint is fairly priced.

**Verdict.** Closed; no more filters without a new definition from marked trades.

## L0123 · Automated key-bar continuation scalp

*entry · NQ; ES · 1-, 2- and 5-min bars, tick fills · closed: no edge · 2026-10*

![Key-bar continuation: buy just after a large bar closes, with a 1 ATR stop and a 1.5 ATR target](../charts/L0123.svg)

**Idea.** Enter in the direction of a just-closed key bar (range at least 1.75 ATR, body at least half, small tail) 250 milliseconds after the close, with a 1 ATR stop and one of three exits: three-contract scale-out, a one-minute hold, or a 1.5 ATR target.

**Test.** Tick tape with train and 2023-and-later test periods against random-bar controls.

**Result.** Test period per contract: scale-out NQ -$17 and ES -$24; one-minute hold -$18 and -$21; 1.5 ATR target -$18 and -$25; 0 of 4 years; no better than random. The shape adds nothing over any big bar. The apparent profit of the same setup when traded by hand turned out to be a sizing effect.

**Verdict.** Fails; do not re-test mechanical key-bar continuation scalps.

## L0124 · Bull / bear flag breakout above the peak

*entry · NQ; ES · 2/5/15-min · closed: no edge · 2026-10 · bar or data study*

*As reported, not re-verified: 40 trades*

![Bull flag breakout: buy the first close beyond the pole's peak after a shallow pullback](../charts/L0124.svg)

**Idea.** After a pole of 3 ATR or more and a shallow 2 to 11 bar pullback, enter on the first close beyond the pole's peak with a stop under the flag. Also tested: a recovered breakdown or failed breakout of any 24-bar range.

**Test.** Python test on NQ and ES at 2, 5 and 15 minutes, split into two periods.

**Result.** NQ 5-minute bull flag -$18 / +$45 a trade and bear -$48 / +$15; 2-minute negative; 15-minute positive but only 30 to 40 trades a year (t under 1); ES no. Failed breaks of any range lost (-$12 to -$27).

**Verdict.** No cell passes; only the tight-range failed breakout survived as a lead.

## L0125 · Candle personality (path of the forming 3-minute bar)

*study · NQ; ES · 3-min · closed: no edge · 2026-10*

**Idea.** Read how a 3-minute bar forms (pokes above the prior high, fading reclaims, speed of rejection, reclaim depth) to predict the next bar or a small scalp, at any bar and at moving-average and VWAP levels.

**Test.** One-second data, NQ 2023-01 to 2026-10 (927 days) and ES (517 days), fit 2023-24 and judged 2025-26; then a walk-forward boosted model on 236,000 forming-bar rows with 31 path features.

**Result.** The next bar was a coin toss (NQ mean +0.3 tick, sd 67) and the top-minus-bottom split flipped sign between halves. No level helped (2 of 15 NQ cells, none repeating on ES). Model AUC 0.510 against 0.506 for position alone; decile scalps lost $1.5 to $2.1 a micro contract, which is the round trip.

**Verdict.** The path of an ordinary wick bar carries no usable information.

## L0126 · Double tops, triangles and head-and-shoulders

*entry · NQ; ES · 2/5/15-min · closed: no edge · 2026-10 · bar or data study*

![Double top: sell the second test of a prior high](../charts/L0126.svg)

**Idea.** Trade textbook swing patterns: fade the second test of a double top or bottom or trade its neckline break, ascending / descending / symmetrical triangles, and head-and-shoulders.

**Test.** Python screen on NQ and ES at three timeframes, judged on 2023 onward only.

**Result.** Nothing passed even the relaxed 2023-onward bar.

**Verdict.** No edge in the swing patterns.

## L0127 · Failed hourly key bar stop-run scalp

*entry · NQ; ES · 60-min key bar, 5-min exits · closed: one market regime only · 2026-10*

![Failed key bar: sell short when the low of a strong hourly up bar is broken later in the session](../charts/L0127.svg)

**Idea.** When the low of an hourly bullish key bar (a large-bodied bar) is broken in the same session, sell short two ticks below it and scalp the stop run (mirror for bearish bars).

**Test.** NQ and ES 2019 to 2026 with ordinary-bar and flipped-side controls; later checked by another trader on 2014 to 2026.

**Result.** NQ shorts +$30.8 to +$38.8 a trade (t about 2, 6 of 8 years); ES -$2 to +$7; the long side nothing. On 2014-18 the same rule makes +$1 to +$2 a trade, and the result flips sign if the fill minute can book the stop.

**Verdict.** Fails the requirement that both symbols pass and does not exist before 2019; closed.

## L0128 · Higher-timeframe key-bar levels: retest, stop run, pullback

*entry · NQ; ES · 15-, 30-, 60- and 240-min · closed: no edge · 2026-10 · bar or data study*

![Key-bar retest: buy when price comes back to the high of a bullish key bar](../charts/L0128.svg)

**Idea.** Trade off key bars on four timeframes three ways: a stop run through the bar, a retest of its extreme after a continuation bar, or a pullback to the volume-weighted average anchored at the bar; then runner, regular-hours and stop-and-reverse variations.

**Test.** 288 cells on NQ and ES, then 52 variation cells, with ordinary-bar controls.

**Result.** 2 of 288 single-symbol passes, none on both symbols; 0 of 52 variations pass on both. The best lead, a long retest of a bullish 30- or 60-minute key bar's high, made +$26 (NQ, t 2.0) and +$16 (ES, t 1.7) a trade. Runner profit on NQ equalled the ordinary-bar control.

**Verdict.** Line closed; key-bar levels need a new definition before any retest.

## L0129 · Index non-confirmation (NQ high unconfirmed by ES)

*entry · NQ; ES · 5-min · closed: no edge · 2026-10 · bar or data study*

![Non-confirmation fade: sell a new high in one index that the other index does not match](../charts/L0129.svg)

**Idea.** Fade a new high in one index future that the other index future does not confirm, and the reverse.

**Test.** Bar study on NQ and ES, train and test periods, as part of a set of divergence tests.

**Result.** Failed in both directions; the source note gives no per-trade figure.

**Verdict.** Fail.

## L0130 · Key-bar and wick entries at a flat channel

*entry · NQ; ES · 5-min · closed: no edge · 2026-10 · replay engine*

![Flat channel breakout: buy when a wide key bar closes out of the channel](../charts/L0130.svg)

**Idea.** Join a key-bar (wide-range bar) breakout out of a flat channel, fade a wick rejection at the band, or fade only the key-bar pushes.

**Test.** Bar study and a replay-engine campaign with 20 seeds.

**Result.** The key-bar breakout join loses $137 / $167 a trade on NQ; the wick-rejection fade equals random; the key-bar-only fade in the replay engine looked good to 2024 but faded in 2025-26: +$10 a trade on 56 trades with the standard channel and -$5 on 80 trades with the shorter one, better than only 9 and 11 of 20 random seeds.

**Verdict.** Closed; the plain close beyond the band is the only form that works.

**Replay runs.** Every replay-engine run tied to this idea, computed for this edition: one contract a trade, after $3.98 a round trip, whole trade list. "Windows" is the number of contract periods in the list. See the README for the definitions. The viewer (`index.html`) shows a board and an equity curve for each row.

| Run | Market | Windows | Trades | Wins | Net P&L | $ a trade | Profit factor | Sharpe | Max drawdown | Avg win | Avg loss | Largest win | Largest loss | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fade only on wide-range-bar pushes, shorter channel, intraday bars | NQ | 31 | 459 | 57 % | +$65,358 | +$142 | 1.37 | 0.89 | -$13,845 | +$925 | -$890 | +$4,316 | -$4,809 | +2.57 |
| Fade only on wide-range-bar pushes, standard channel, intraday bars | NQ | 31 | 344 | 53 % | +$37,741 | +$110 | 1.27 | 0.61 | -$12,493 | +$995 | -$873 | +$3,141 | -$3,119 | +1.77 |
| Random-entry control seed 01, shorter-channel key-bar arm (control) | NQ | 31 | 463 | 53 % | +$15,197 | +$33 | 1.09 | 0.23 | -$22,349 | +$774 | -$808 | +$4,996 | -$4,024 | +0.66 |
| Random-entry control seed 01, standard-channel key-bar arm (control) | NQ | 31 | 323 | 48 % | -$6,206 | -$19 | 0.95 | -0.10 | -$22,846 | +$849 | -$821 | +$4,591 | -$4,619 | -0.30 |
| Random-entry control seed 02, shorter-channel key-bar arm (control) | NQ | 31 | 490 | 55 % | +$28,830 | +$59 | 1.17 | 0.43 | -$19,603 | +$741 | -$764 | +$4,996 | -$5,919 | +1.24 |
| Random-entry control seed 02, standard-channel key-bar arm (control) | NQ | 31 | 359 | 49 % | -$27,524 | -$77 | 0.83 | -0.45 | -$30,780 | +$738 | -$869 | +$4,186 | -$7,374 | -1.28 |
| Random-entry control seed 03, shorter-channel key-bar arm (control) | NQ | 31 | 461 | 50 % | +$18,785 | +$41 | 1.13 | 0.34 | -$12,826 | +$716 | -$650 | +$3,866 | -$3,154 | +0.96 |
| Random-entry control seed 03, standard-channel key-bar arm (control) | NQ | 31 | 345 | 53 % | +$11,282 | +$33 | 1.09 | 0.18 | -$33,833 | +$760 | -$798 | +$5,801 | -$3,859 | +0.53 |
| Random-entry control seed 04, shorter-channel key-bar arm (control) | NQ | 31 | 463 | 49 % | -$23,643 | -$51 | 0.87 | -0.37 | -$28,712 | +$699 | -$779 | +$3,756 | -$4,554 | -1.05 |
| Random-entry control seed 04, standard-channel key-bar arm (control) | NQ | 31 | 319 | 51 % | -$1,695 | -$5 | 0.99 | -0.03 | -$18,873 | +$818 | -$866 | +$3,736 | -$7,894 | -0.08 |
| Random-entry control seed 05, shorter-channel key-bar arm (control) | NQ | 31 | 474 | 48 % | -$35,027 | -$74 | 0.83 | -0.51 | -$49,498 | +$730 | -$832 | +$4,631 | -$5,794 | -1.47 |
| Random-entry control seed 05, standard-channel key-bar arm (control) | NQ | 31 | 348 | 51 % | +$16,895 | +$49 | 1.12 | 0.28 | -$17,079 | +$857 | -$807 | +$7,191 | -$3,364 | +0.81 |
| Random-entry control seed 06, shorter-channel key-bar arm (control) | NQ | 31 | 462 | 51 % | +$12,926 | +$28 | 1.08 | 0.21 | -$18,619 | +$760 | -$730 | +$5,901 | -$4,554 | +0.60 |
| Random-entry control seed 06, standard-channel key-bar arm (control) | NQ | 31 | 360 | 52 % | -$18,543 | -$52 | 0.88 | -0.29 | -$25,599 | +$704 | -$878 | +$3,501 | -$4,634 | -0.84 |
| Random-entry control seed 07, shorter-channel key-bar arm (control) | NQ | 31 | 455 | 49 % | -$221 | $0 | 1.00 | -0.00 | -$29,644 | +$865 | -$840 | +$6,816 | -$11,104 | -0.01 |
| Random-entry control seed 07, standard-channel key-bar arm (control) | NQ | 31 | 343 | 47 % | -$6,675 | -$19 | 0.95 | -0.12 | -$14,728 | +$804 | -$757 | +$5,021 | -$3,509 | -0.35 |
| Random-entry control seed 08, shorter-channel key-bar arm (control) | NQ | 31 | 438 | 48 % | +$2,197 | +$5 | 1.01 | 0.04 | -$28,518 | +$725 | -$665 | +$3,766 | -$3,134 | +0.11 |
| Random-entry control seed 08, standard-channel key-bar arm (control) | NQ | 31 | 336 | 47 % | -$44,122 | -$131 | 0.71 | -0.81 | -$53,389 | +$680 | -$860 | +$3,111 | -$4,864 | -2.33 |
| Random-entry control seed 09, shorter-channel key-bar arm (control) | NQ | 31 | 468 | 52 % | -$2,618 | -$6 | 0.99 | -0.04 | -$21,642 | +$765 | -$824 | +$4,371 | -$6,154 | -0.11 |
| Random-entry control seed 09, standard-channel key-bar arm (control) | NQ | 31 | 372 | 52 % | +$46,029 | +$124 | 1.36 | 0.72 | -$11,793 | +$898 | -$730 | +$6,856 | -$4,109 | +2.10 |
| Random-entry control seed 10, shorter-channel key-bar arm (control) | NQ | 31 | 452 | 51 % | -$4,024 | -$9 | 0.98 | -0.06 | -$40,298 | +$735 | -$780 | +$3,766 | -$4,289 | -0.19 |
| Random-entry control seed 10, standard-channel key-bar arm (control) | NQ | 31 | 361 | 49 % | +$7,203 | +$20 | 1.05 | 0.12 | -$31,563 | +$800 | -$730 | +$4,596 | -$3,404 | +0.35 |
| Random-entry control seed 11, shorter-channel key-bar arm (control) | NQ | 31 | 458 | 47 % | -$27,663 | -$60 | 0.86 | -0.39 | -$56,159 | +$782 | -$819 | +$6,126 | -$4,549 | -1.13 |
| Random-entry control seed 11, standard-channel key-bar arm (control) | NQ | 31 | 336 | 48 % | +$26,808 | +$80 | 1.22 | 0.43 | -$13,072 | +$943 | -$705 | +$8,431 | -$2,884 | +1.23 |
| Random-entry control seed 12, shorter-channel key-bar arm (control) | NQ | 31 | 488 | 51 % | -$20,557 | -$42 | 0.90 | -0.31 | -$29,708 | +$709 | -$818 | +$3,721 | -$5,744 | -0.90 |
| Random-entry control seed 12, standard-channel key-bar arm (control) | NQ | 31 | 337 | 47 % | -$19,501 | -$58 | 0.86 | -0.35 | -$24,883 | +$756 | -$785 | +$2,751 | -$3,889 | -1.02 |
| Random-entry control seed 13, shorter-channel key-bar arm (control) | NQ | 31 | 462 | 51 % | +$52,276 | +$113 | 1.33 | 0.79 | -$15,465 | +$888 | -$703 | +$6,666 | -$2,629 | +2.28 |
| Random-entry control seed 13, standard-channel key-bar arm (control) | NQ | 31 | 329 | 46 % | -$26,794 | -$81 | 0.83 | -0.42 | -$40,583 | +$841 | -$884 | +$5,061 | -$4,124 | -1.21 |
| Random-entry control seed 14, shorter-channel key-bar arm (control) | NQ | 31 | 480 | 49 % | +$355 | +$1 | 1.00 | 0.01 | -$17,297 | +$726 | -$689 | +$4,921 | -$3,259 | +0.02 |
| Random-entry control seed 14, standard-channel key-bar arm (control) | NQ | 31 | 380 | 48 % | +$26,383 | +$69 | 1.19 | 0.39 | -$19,835 | +$913 | -$706 | +$4,921 | -$4,054 | +1.13 |
| Random-entry control seed 15, shorter-channel key-bar arm (control) | NQ | 31 | 492 | 50 % | +$5,547 | +$11 | 1.03 | 0.09 | -$20,671 | +$722 | -$711 | +$4,176 | -$3,764 | +0.25 |
| Random-entry control seed 15, standard-channel key-bar arm (control) | NQ | 31 | 358 | 48 % | -$16,725 | -$47 | 0.89 | -0.27 | -$31,957 | +$791 | -$804 | +$3,876 | -$4,504 | -0.77 |
| Random-entry control seed 16, shorter-channel key-bar arm (control) | NQ | 31 | 492 | 49 % | +$12,672 | +$26 | 1.07 | 0.21 | -$15,873 | +$754 | -$685 | +$3,126 | -$3,269 | +0.60 |
| Random-entry control seed 16, standard-channel key-bar arm (control) | NQ | 31 | 366 | 48 % | -$13,202 | -$36 | 0.91 | -0.23 | -$26,450 | +$794 | -$788 | +$4,196 | -$4,609 | -0.65 |
| Random-entry control seed 17, shorter-channel key-bar arm (control) | NQ | 31 | 442 | 50 % | -$9,684 | -$22 | 0.94 | -0.15 | -$29,648 | +$746 | -$783 | +$6,091 | -$5,034 | -0.44 |
| Random-entry control seed 17, standard-channel key-bar arm (control) | NQ | 31 | 364 | 47 % | +$2,986 | +$8 | 1.02 | 0.05 | -$17,866 | +$856 | -$743 | +$7,796 | -$3,334 | +0.14 |
| Random-entry control seed 18, shorter-channel key-bar arm (control) | NQ | 31 | 467 | 48 % | +$846 | +$2 | 1.00 | 0.01 | -$17,788 | +$838 | -$769 | +$4,631 | -$3,889 | +0.03 |
| Random-entry control seed 18, standard-channel key-bar arm (control) | NQ | 31 | 323 | 53 % | +$46,219 | +$143 | 1.45 | 0.82 | -$12,299 | +$865 | -$669 | +$5,666 | -$3,324 | +2.37 |
| Random-entry control seed 19, shorter-channel key-bar arm (control) | NQ | 31 | 485 | 48 % | -$13,805 | -$28 | 0.93 | -0.21 | -$23,784 | +$743 | -$754 | +$5,396 | -$5,919 | -0.60 |
| Random-entry control seed 19, standard-channel key-bar arm (control) | NQ | 31 | 365 | 46 % | -$24,958 | -$68 | 0.84 | -0.42 | -$33,839 | +$758 | -$781 | +$6,231 | -$4,044 | -1.21 |
| Random-entry control seed 20, shorter-channel key-bar arm (control) | NQ | 31 | 462 | 49 % | +$24,646 | +$53 | 1.15 | 0.38 | -$14,918 | +$830 | -$703 | +$4,491 | -$3,269 | +1.09 |
| Random-entry control seed 20, standard-channel key-bar arm (control) | NQ | 31 | 346 | 50 % | +$4,468 | +$13 | 1.03 | 0.07 | -$23,962 | +$813 | -$787 | +$3,371 | -$4,429 | +0.21 |


## L0131 · Manual-tool trade management on coded pullback entries

*entry · NQ · 1-min · closed: no edge · 2026-10*

*As reported, not re-verified: 10 trades*

![Pullback to the 21-bar EMA with a tight stop and target](../charts/L0131.svg)

**Idea.** Automate frequent entries (1-minute EMA 21 pullbacks and key-bar pullbacks) with the tight management of a manual-trading tool: 1 ATR stop, 1.5 ATR target, break-even trigger, scale-out leg and short clocks.

**Test.** Minute simulator of the management rules on NQ 2023-26, at 5 to 10 trades a day, against random entries under the same management.

**Result.** -$14 to -$22 per contract per trade against -$16 for random entries. Management variants move the win rate from 31 % to 49 % but not the expectancy.

**Verdict.** Fails; tight management does not create an edge on a coded entry.

## L0132 · Mechanical wick / level / average-curl scalp, 0.7 ATR target

*entry · NQ · 1-min and 3-min · closed: no edge · 2026-10*

![Wick scalp at a level: buy a wick off a round number, target 0.7 ATR, stop 1.15 ATR](../charts/L0132.svg)

**Idea.** Enter on a wick bar, a wick off a round number, with a curl in a volume-weighted moving average, or just near a level, target 0.7 ATR with a 1.15 ATR stop.

**Test.** 930 NQ days against random entries with the same bracket.

**Result.** All versions reach the target 60 to 62 % of the time (break-even 62 %) and lose $2 to $4 a trade in every year, the same as random entries. A shallow-pullback-to-level candidate that showed 72 to 74 % on five days is 61 % and -$2.8 a trade over 930 days.

**Verdict.** The pattern is the driftless-walk rate; five-day controls mislead.

## L0133 · Other divergences: oscillators, MA slope, flow lines

*entry · NQ; ES; YM; RTY · 5-min · closed: no edge · 2026-10*

![Oscillator divergence: sell when price makes a higher swing high and the oscillator does not](../charts/L0133.svg)

**Idea.** Trade swing divergence between price and other indicators (Laguerre RSI, stochastic, MACD, the Klinger oscillator, on-balance volume, moving-average slope, hidden divergence, the slope of ZenTrend (my open-source trend indicator) and the SPY/QQQ signed tape flow lines), or a new 20-bar high while the higher-timeframe slope falls.

**ZenTrend.** It compares how fast a short and a longer regression line are moving. The script is open source. [How it is calculated](../zentrend.md)

**Test.** 16 oscillator and slope cells plus 7 flow and trend-line cells on four index futures, train and test periods.

**Result.** Laguerre RSI, stochastic and MACD were small positive in 2023+ and at or below zero in 2018-22; the falling-slope type was negative everywhere; Klinger, on-balance volume, slope swings and hidden divergence showed nothing. Divergence on ZenTrend lost $13 (NQ) and $20 (ES) a trade and divergence on the fast flow line lost $42 and $67.

**Verdict.** Closed; none is adoptable.

## L0134 · Second rejection or double top at the 2 ATR band

*entry · NQ; ES · 1-min and 3-min · closed: no edge · 2026-10*

*As reported, not re-verified: 7,759 trades*

![Second rejection: sell the second failed touch of the 2 ATR band and aim for the average](../charts/L0134.svg)

**Idea.** After price rejects the 2 ATR band twice (touch and close back inside, a reset, then another), fade back to the volume-weighted moving average with a stop beyond both highs.

**Test.** NQ and ES regular hours with first, second and third rejections compared, mirrors and 20 placebos.

**Result.** Second rejection on NQ 1-minute -$23.2 a trade on 7,759 trades (14 of 20 placebos), against -$22.7 for the first and -$22.4 for the third or later; true double top -$23.3; ES -$45.4.

**Verdict.** The second touch is the same as the first; closed.

## L0135 · Strong candle, top wick, pullback to the lower third

*entry · NQ; MNQ · 3- to 15-min · closed: no edge · 2026-10*

*As reported, not re-verified: 66 % wins*

![Pullback inside a strong candle: buy when it falls back into its lower third](../charts/L0135.svg)

**Idea.** A discretionary setup made mechanical: a strong candle makes a top wick, pulls back into its lower third, buy with a target of 0.7 times the 1-minute ATR or the candle high. A second version waits for a 3-minute bar to resume after a 5-minute impulse.

**Test.** 930 NQ days of 1-second data, two halves, a mirror, 18 exit cells and 20 random seeds.

**Result.** Primary cell: -$1.46 and -$2.68 per MNQ in the two halves (707 and 671 trades, 66 % wins against about 70 % needed). The resumption version makes -$0.91 and -$3.36 (1,056 and 1,064 trades) and beats 0 of 20 seeds. A first inverse reading of about +$3 was a bug in the short exits; corrected, there is no inversion edge.

**Verdict.** A coin-flip pullback with a bracket that needs more wins than it gets; the discretionary version depends on context the rule does not have.

## L0136 · Weakening pushes (smaller, slower second leg)

*entry · NQ; ES · 5-min · closed: one market regime only · 2026-10 · bar or data study*

*As reported, not re-verified: 8 trades*

![Weakening pushes: sell when the second push up is smaller and slower than the first](../charts/L0136.svg)

**Idea.** Fade a move whose second push is less than 0.6 times the first push and slower.

**Test.** Bar study on NQ and ES 2018 to 2026, then another trader's run on 2014 to 2018.

**Result.** NQ +$102 a trade in training and +$307 in test but only about 8 trades a year (t 1.87), ES mixed; it lost in 2014-18. RSI added nothing on top of the pattern.

**Verdict.** A rare pattern with a 2023+ tilt; not adoptable.

## L0137 · Wick joins at 1.5 to 2 ATR and calm fades

*entry · NQ; ES · 1-min · closed: no edge · 2026-10*

![Wick join: buy a dip that holds on a wick while price is stretched 1.5 to 2 ATR](../charts/L0137.svg)

**Idea.** Join a stretch of 1.5 to 2 ATR on a 1-minute wick (held dip, band retest or pullback-then-go), or fade the first close into the 1 to 2 ATR zone when the 15-minute chart is calm; 0.7 ATR target and 1 ATR stop.

**Zones.** Not a higher-timeframe price zone. Here the zone is a distance from a moving average, measured in ATR (average true range), so it moves with price. [How zones are built](../zones.md)

**Test.** NQ 2018-26 regular hours, phase 1 of a validation plan with 20 placebos.

**Result.** Base join -$16.5 a trade; the three wick types -$16.8, -$15.9 and -$13.0; the calm fade -$19.6 and worse than its base. Every cell wins 55 to 57 % against about 60 % needed.

**Verdict.** Failed at the first gate and closed.

## L0138 · 'Already turned' gate before a fade

*gate · NQ · 5 seconds to 5 minutes · closed: no edge · 2026-11*

![Fade gate: sell a run up only after price has already turned down](../charts/L0138.svg)

**Idea.** Fire a fade only once price has already turned over the last 60 seconds, 5 seconds, or on 1-minute and 3-minute candles.

**Test.** A replica of the fade rule with its real trigger condition on NQ 2025-26.

**Result.** All gates together -$2.15 and -$2.37 a contract by year, against -$2.03 and -$2.44 with no gate.

**Verdict.** Fail: only fewer trades.

## L0139 · Candle-turn entry timing for fade signals

*entry · NQ; MNQ; MES; M2K · 1-min forming candle · closed: costs eat the edge · 2026-11*

![Candle-turn timing: after a fade signal, sell when the forming 1-minute candle first trades below its open](../charts/L0139.svg)

**Idea.** On a fade signal, enter when the forming 1-minute candle first trades in the trade's direction beyond its open, instead of entering at once, waiting for a pace trigger, or waiting for a closed candle.

**Test.** 94,116 NQ signals from 2025-01 to 2026-09 each judged alone, with a later confirmation window and 2019-2024 data.

**Result.** Immediate -$2.03, pace trigger -$2.06, candle turn -$1.56 a contract; same-signal gain +$0.37 in both years. Per signal the candle turn and the pace trigger are equal: the pace wait skips a very bad 11 % of signals (about -$24.6 each) and pays about $3 a trade in worse fills on the rest.

**Verdict.** A small real entry improvement that never reaches zero.

## L0140 · Door-slam chop entry as a mechanical rule

*entry · NQ; MNQ · 1-min, +16 / -20 point bracket · closed: no edge · 2026-11*

*As reported, not re-verified: 4,927 trades*

![Chop entry: sell a candle that is already moving back toward the average](../charts/L0140.svg)

**Idea.** When price is near its 1-minute 21-bar volume-weighted average (chop), enter toward the line on a candle already moving at least 0.25 ATR toward it, with at least 16 points of room and the 15-minute trend agreeing.

**Test.** Tick test on 1,231 NQ tape days 2023-01 to 2026-11-05 with 20 random placebos, after an 18-day first look.

**Result.** The rule lost $2.87 per MNQ on 4,927 trades (day t -5.2, every year negative) and beat only 4 of 20 random placebos; the trend filter added nothing. The 18-day figure of +$0.19 was noise.

**Verdict.** Rule closed.

## L0141 · Fade when the forming candle is against the fade

*gate · NQ; MNQ · 1-min · retracted: data or code error · 2026-11*

![Fade gate: sell a stretched move only while the forming candle is still rising](../charts/L0141.svg)

**Idea.** Take a fade in the stretch zone only when the forming 1-minute candle is still moving against the fade by 0.15 ATR.

**Zones.** Not a higher-timeframe price zone. Here the zone is a distance from a moving average, measured in ATR (average true range), so it moves with price. [How zones are built](../zones.md)

**Test.** Searched on random in-zone moments 2025-26, frozen, passed a 2019-24 holdout; then re-run as a trigger that fires on the first qualifying second.

**Result.** On random moments it passed the holdout (+$3.93 at depth 1 to 1.5 ATR, day t 7.0). As a rule a program can follow it makes -$1.45 and -$1.44; 0 of 8 pass.

**Verdict.** A sampling artefact: random moments in a zone are length-biased, so every filter found that way must be re-run as a trigger.

## L0142 · Fades right after a spike bar or a bar on its extreme

*gate · NQ; MES; M2K · 1-min · closed: no edge · 2026-11*

![Spike filter: skip a fade when the bar before it was a big spike against the fade](../charts/L0142.svg)

**Idea.** Avoid fading straight after a big spike against the fade (2 or more ATR in 60 seconds) or after a big bar that closed within 10 % of its extreme.

**Test.** Mechanical candle-turn fades on NQ 2025-26 and 2019-2024, MES and M2K, regular hours and outside hours.

**Result.** In regular hours spike fades were not worse (+$3.66 gap inside its margin; positive in 5 of 6 older years) and resolved faster. Outside regular hours they were worse (-$3.72 and -$2.97). Big bar on its extreme: +$1.94 on 2025-26 and -$0.41 on 2019-2024, not different. Only lean: last bar against with a range of 2 ATR or more, about -$2.1 to -$4.4.

**Verdict.** Not worse in regular hours; worse outside them.

## L0143 · Wick through the 2 ATR band, mechanical

*entry · NQ; MNQ · 1-min bands · closed: no edge · 2026-11*

![Band wick fade: sell after price pokes above the 2 ATR band and comes part of the way back](../charts/L0143.svg)

**Idea.** After price pokes beyond the 2 ATR band and retraces part of the way, fade back toward the average.

**Test.** First-trigger rule, 36 cells, 2019-2026, plus 35 selection groups.

**Result.** 0 pass and no year positive in any cell: -$1.6 to -$1.8 per micro contract (MNQ), worse with a volume-pace condition added.

**Verdict.** No mechanical edge.

## L0144 · Second-entry tick-bar bot, every version

*entry · NQ; ES; RTY · 150-, 1500- and 2000-tick bars · closed: costs eat the edge · 2026-12*

![Second entry: buy the second push up after a pullback in an up-trend](../charts/L0144.svg)

**Idea.** The author's 2023 to 2025 automated bot: second-entry longs and shorts and higher-low or lower-high entries on tick bars, with an unused machine-learning gate; later ideas were shorts only and entering only on higher lows and lower highs.

**Test.** All 15 source versions replayed in the tick simulator with real fills on NQ, ES and RTY 2019 to 2026 (114 cells plus a 31-cell geometry and filter grid), and a separate 150-tick NQ replay of the short second entry over 13 windows and 13 arms.

**Result.** Every version is about +$5 gross and break-even to negative net; 0 of 114 cells pass, median -$12 a contract. Higher-low and lower-high entries made +$48 a contract on NQ 2019-22 (day t 1.87) but failed on ES (-$32) and RTY. The 150-tick shorts are about $0 gross and -$13.6 to -$18.3 net a trade in both periods; the old log's profit field was not a fill result, and its machine-learning accuracy was leakage.

**Verdict.** Null: the apparent edges came from logs without real fills.

## L0145 · Skip late fades (candle already big the fade way)

*gate · MNQ · Forming 1-min candle · closed: no edge · 2026-12*

![Late-fade skip: no trade when the forming 1-minute candle is already large in the fade direction](../charts/L0145.svg)

**Idea.** Skip a fade when the forming 1-minute candle is already large in the fade direction at the moment the signal fires, on the theory that the move is used up.

**Test.** The fade rule in 2025-26 (5,006 trades) and 2019-24 (21,096 trades), in fixed buckets of candle body and bounce off the 3-minute extreme.

**Result.** Late entries were not worse: in 2025-26 a body of 0.5 ATR or more made +$1.62 plus or minus 1.47 against -$1.77 for a candle still against, and 2019-24 was flat (+$0.02 plus or minus 0.43). Winners took about the same time to reach the target.

**Verdict.** Closed; do not re-test the used-up candle as a skip rule.
