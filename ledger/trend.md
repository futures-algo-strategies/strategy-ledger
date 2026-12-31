# Trend and breakout

23 rejected ideas. Columns and units are explained in the README.

## L0001 · ZenTrend, 5-minute NQ long (earlier keeper)

*entry · NQ · 5-min · closed: one market regime only · 2026-07 · early quick simulation*

**Idea.** ZenTrend (my open-source trend indicator) used as a multi-day trend runner, long side on 5-minute NQ bars; it had been the rule the set of strategies kept.

**ZenTrend.** It compares how fast a short and a longer regression line are moving. The script is open source. [How it is calculated](../zentrend.md)

**Test.** Forward trades on a simulated account 2026-05-01 to 2026-07-21, taken from two sets of records.

**Result.** May +$6,100 a trade, June -$1,449, July -$6,416 a trade; the short mirror made +$8,111 a trade in July. The 2-minute version showed the same pattern and the 3-minute version lost in both directions. The two sets of records disagree on magnitudes.

**Verdict.** The earlier profit was the May rally, not an entry edge.

## L0002 · Multi-timeframe curl (higher frame up, lower frame curls up)

*entry · ES; NQ; RTY; YM · 1- to 15-min · closed: no edge · 2026-07 · early quick simulation*

![Multi-timeframe curl: buy when the 1-minute trend read dips and curls up under a bullish 3-minute read](../charts/L0002.svg)

**Idea.** Long when the 3-minute reading of ZenTrend (my open-source trend indicator) or of the Laguerre RSI is bullish and the 1-minute reading dips and curls back up; also with a 15-minute anchor.

**ZenTrend.** It compares how fast a short and a longer regression line are moving. The script is open source. [How it is calculated](../zentrend.md)

**Test.** 2019-2026 on four symbols: about 470,000 ZenTrend signals and 300,000 Laguerre RSI signals, 17 variants, plus controls for the 15-minute version.

**Result.** ZenTrend variants win 49.3 to 50.6 % and Laguerre variants 48.1 to 49.4 %, with no gradient in strength or dip depth and a negative runner. With a 15-minute gate longs win 51.3 to 51.8 %, but always being long wins 51.2 %, so the curl adds 0.3 to 0.5 points.

**Verdict.** Null for both indicators; the 15-minute version is index drift.

## L0003 · Volume-weighted and exponential average cross entry family

*entry · ES; NQ; RTY · n/a · closed: no edge · 2026-07 · early quick simulation*

*As reported, not re-verified: 82,000 trades*

![Average cross entry: buy where a volume-weighted average crosses above an exponential average](../charts/L0003.svg)

**Idea.** Enter in the direction of a cross between a volume-weighted and an exponential moving average.

**Test.** About 82,000 trades from 2019-06 to 2026-03 in a clean bulk export, long and short legs on three symbols.

**Result.** Every leg has a profit factor of 0.82 to 0.88 with t from -4.97 to -11.10, both halves negative. Mined filters lift it only to about +$6 a trade from -$22.

**Verdict.** The family loses consistently and filters do not rescue it.

## L0004 · Classic entry canon (RSI2, Supertrend, MACD, ADX, NR7)

*entry · NQ; ES · 15-min and 30-min · closed: no edge · 2026-08*

**Idea.** Screen the textbook entries the bot never implemented: RSI(2) dip-buy and its short mirror, Supertrend, inside bar, MACD, ADX / DI and the NR7 narrow-range breakout.

**Test.** 14 classic entries with up to three exit arms on 15 and 30 minutes, NQ and ES, five years, drift placebos per variant.

**Result.** RSI2 failed decisively both ways; Supertrend, inside bar, MACD and ADX / DI showed no edge; NR7 was worse than its own placebo. A random entry with a 2.5 ATR stop averaged -$124 a contract on NQ.

**Verdict.** No edge in the classic canon as implemented here, apart from two weak breakout candidates.

## L0005 · EMA 5-minute NQ short

*entry · NQ · 5-min · closed: did not hold out of sample · 2026-08*

*As reported, not re-verified: 190 trades · 92 % wins*

**Idea.** The short side of a 5-minute EMA strategy on NQ, proposed for promotion after strong forward results.

**Test.** Out-of-sample backtest over 2022 to 2025.

**Result.** The forward +$133 a trade was front-loaded (a 92 % win rate in April on thirteen trades); the out-of-sample backtest was -$15 a trade and negative in 3 of 4 years. The whole positive part of the EMA 5-minute book was about 190 trades of noise.

**Verdict.** Did not hold out of sample.

## L0006 · Three cross-symbol entries

*entry · NQ; ES; RTY · n/a · retracted: did not hold out of sample · 2026-08 · replay engine*

*As reported, not re-verified: 5,176 trades*

**Idea.** Enter one index future using a signal computed on a partner index (Laguerre RSI or EMA 21 on the partner).

**Test.** First replay-engine run on 90 paired windows and 5,176 trades against a bracket-matched random long.

**Result.** Against the random long: ES -$14.66 against +$20.61 a contract, NQ +$25.60 against +$31.47, RTY +$0.20 against +$4.97. The earlier +$13.43 a trade claim came from a study that chose its cell on the test set, reported gross, and was long-only over a rising market.

**Verdict.** All three lose to a random long; the earlier claim is withdrawn.

**Replay runs.** Every replay-engine run tied to this idea, computed for this edition: one contract a trade, after $3.98 a round trip, whole trade list. "Windows" is the number of contract periods in the list. See the README for the definitions. The viewer (`index.html`) shows a board and an equity curve for each row.

| Run | Market | Windows | Trades | Wins | Net P&L | $ a trade | Profit factor | Sharpe | Max drawdown | Avg win | Avg loss | Largest win | Largest loss | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Three partner-index entries, long, 90 paired windows | NQ | 30 | 1,402 | 46 % | +$46,925 | +$33 | 1.07 | 0.30 | -$36,073 | +$1,064 | -$835 | +$11,566 | -$9,684 | +0.84 |
| Three partner-index entries, long, 90 paired windows | ES | 30 | 1,291 | 45 % | -$20,213 | -$16 | 0.95 | -0.23 | -$34,782 | +$625 | -$541 | +$6,496 | -$5,579 | -0.63 |
| Three partner-index entries, long, 90 paired windows | RTY | 30 | 2,441 | 43 % | -$4,300 | -$2 | 0.99 | -0.05 | -$36,768 | +$458 | -$351 | +$4,001 | -$3,804 | -0.15 |
| Random long, stop 1.5 ATR, target 3 ATR, same windows (control) | NQ | 30 | 3,810 | 45 % | +$121,941 | +$32 | 1.07 | 0.48 | -$43,892 | +$1,111 | -$850 | +$12,026 | -$12,604 | +1.33 |
| Random long, stop 1.5 ATR, target 3 ATR, same windows (control) | ES | 30 | 3,824 | 43 % | +$75,293 | +$20 | 1.07 | 0.48 | -$33,881 | +$682 | -$481 | +$7,609 | -$7,279 | +1.34 |
| Random long, stop 1.5 ATR, target 3 ATR, same windows (control) | RTY | 30 | 3,824 | 44 % | +$17,980 | +$5 | 1.03 | 0.19 | -$33,320 | +$412 | -$316 | +$4,821 | -$4,439 | +0.53 |


## L0007 · EMA 8/21 cross gated on low Choppiness

*entry · NQ; ES; YM; RTY; CL · 2-min · retracted: data or code error · 2026-09 · replay engine*

*As reported, not re-verified: 8,058 trades*

![EMA cross with a trend gate: buy when the 8 EMA crosses above the 21 EMA and Choppiness is below 38.2](../charts/L0007.svg)

**Idea.** Trade a plain 8/21 EMA crossover in both directions only when the 14-bar Choppiness Index is below 38.2 (trending), optionally also requiring a Hurst reading below 0.80, with a fixed ATR bracket (stop swept from 1.5 down to 0.75 ATR).

**Test.** Entry census join, walk-forward, then replay-engine runs over 122 windows on four index futures, stop and target sweeps, and a 59-window crude oil run.

**Result.** Early runs showed +$54.33 a trade on 8,058 trades and a walk-forward stop of 0.75 ATR at +$32.44 a contract. Under the stale-quote guard NQ fell to +$41 and then +$20 a contract with the other symbols near zero, and on 2026-09-09 the whole edge was traced to 88 fills at the first print after the 18:00 Globex reopen; without them the final configuration made -$6.13 a contract. Crude was null at 2 and 5 minutes.

**Verdict.** Void: every earlier figure was a fill artifact.

**Replay runs.** Every replay-engine run tied to this idea, computed for this edition: one contract a trade, after $3.98 a round trip, whole trade list. "Windows" is the number of contract periods in the list. See the README for the definitions. The viewer (`index.html`) shows a board and an equity curve for each row.

| Run | Market | Windows | Trades | Wins | Net P&L | $ a trade | Profit factor | Sharpe | Max drawdown | Avg win | Avg loss | Largest win | Largest loss | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Chop-gated cross as deployed | NQ | 31 | 651 | 24 % | +$122,139 | +$188 | 2.16 | 1.33 | -$8,556 | +$1,450 | -$214 | +$17,106 | -$1,279 | +3.80 |
| Chop-gated cross as deployed | ES | 31 | 563 | 25 % | +$74,184 | +$132 | 2.44 | 1.50 | -$3,375 | +$903 | -$121 | +$5,759 | -$891 | +4.31 |
| Chop-gated cross as deployed | YM | 30 | 743 | 24 % | +$32,183 | +$43 | 1.58 | 0.98 | -$6,241 | +$488 | -$99 | +$5,711 | -$819 | +2.73 |
| Chop-gated cross as deployed | RTY | 30 | 784 | 22 % | +$23,025 | +$29 | 1.53 | 0.87 | -$4,420 | +$387 | -$71 | +$6,191 | -$534 | +2.41 |
| Chop-gated cross as deployed, clean engine, 2-minute bars | NQ | 31 | 1,569 | 24 % | +$31,505 | +$20 | 1.18 | 0.71 | -$11,979 | +$530 | -$145 | +$4,701 | -$3,319 | +2.03 |
| Chop-gated cross as deployed, clean engine, 2-minute bars | ES | 31 | 1,547 | 24 % | +$9,818 | +$6 | 1.09 | 0.26 | -$11,483 | +$325 | -$93 | +$5,521 | -$4,441 | +0.73 |
| Chop-gated cross as deployed, clean engine, 2-minute bars | YM | 30 | 2,369 | 22 % | +$606 | $0 | 1.01 | 0.03 | -$9,798 | +$204 | -$56 | +$1,971 | -$549 | +0.08 |
| Chop-gated cross as deployed, clean engine, 2-minute bars | RTY | 30 | 3,156 | 21 % | -$16,086 | -$5 | 0.84 | -0.98 | -$16,926 | +$131 | -$41 | +$1,436 | -$1,994 | -2.72 |
| Chop-gated cross as deployed, NQ and ES | NQ | 31 | 1,569 | 24 % | +$31,505 | +$20 | 1.18 | 0.71 | -$11,979 | +$530 | -$145 | +$4,701 | -$3,319 | +2.03 |
| Chop-gated cross as deployed, NQ and ES | ES | 31 | 1,547 | 24 % | +$9,818 | +$6 | 1.09 | 0.26 | -$11,483 | +$325 | -$93 | +$5,521 | -$4,441 | +0.73 |
| Chop-gated cross as deployed, stale-quote guard on | NQ | 31 | 653 | 23 % | +$20,796 | +$32 | 1.17 | 0.40 | -$13,401 | +$913 | -$238 | +$6,006 | -$4,529 | +1.15 |
| Chop-gated cross as deployed, stale-quote guard on | ES | 31 | 564 | 23 % | +$6,618 | +$12 | 1.10 | 0.19 | -$12,358 | +$565 | -$154 | +$5,759 | -$3,941 | +0.54 |
| Chop-gated cross as deployed, stale-quote guard on | YM | 30 | 744 | 24 % | +$1,664 | +$2 | 1.03 | 0.08 | -$7,759 | +$361 | -$108 | +$1,801 | -$849 | +0.23 |
| Chop-gated cross as deployed, stale-quote guard on | RTY | 30 | 784 | 22 % | +$2,275 | +$3 | 1.05 | 0.14 | -$7,862 | +$290 | -$77 | +$1,941 | -$1,169 | +0.39 |
| Chop-gated cross on crude oil, 2-minute bars | CL | 59 | 12,534 | 24 % | -$103,225 | -$8 | 0.84 | -1.49 | -$114,718 | +$180 | -$69 | +$7,286 | -$10,504 | -3.62 |
| Chop-gated cross on crude oil, 5-minute bars | CL | 59 | 4,323 | 25 % | -$41,936 | -$10 | 0.87 | -0.77 | -$65,081 | +$271 | -$101 | +$3,976 | -$4,004 | -1.86 |
| Chop-gated cross plus Hurst below 0.80 | NQ | 31 | 354 | 26 % | +$93,926 | +$265 | 2.63 | 1.17 | -$5,540 | +$1,648 | -$220 | +$17,106 | -$904 | +3.37 |
| Chop-gated cross plus Hurst below 0.80 | NQ | 31 | 896 | 25 % | +$26,884 | +$30 | 1.28 | 0.79 | -$8,089 | +$550 | -$140 | +$4,701 | -$1,409 | +2.25 |
| Chop-gated cross plus Hurst below 0.80 | ES | 31 | 333 | 23 % | +$44,075 | +$132 | 2.36 | 1.11 | -$3,835 | +$982 | -$127 | +$5,759 | -$891 | +3.16 |
| Chop-gated cross plus Hurst below 0.80 | ES | 31 | 868 | 23 % | +$5,545 | +$6 | 1.09 | 0.19 | -$11,183 | +$345 | -$96 | +$5,521 | -$4,441 | +0.53 |
| Chop-gated cross plus Hurst below 0.80 | YM | 30 | 429 | 23 % | +$12,363 | +$29 | 1.37 | 0.62 | -$3,667 | +$470 | -$100 | +$3,166 | -$819 | +1.72 |
| Chop-gated cross plus Hurst below 0.80 | RTY | 30 | 412 | 21 % | +$2,130 | +$5 | 1.08 | 0.19 | -$5,043 | +$313 | -$78 | +$1,161 | -$534 | +0.51 |
| Chop-gated cross plus Hurst below 0.80, 2-minute bars | NQ | 31 | 896 | 25 % | +$26,884 | +$30 | 1.28 | 0.79 | -$8,089 | +$550 | -$140 | +$4,701 | -$1,409 | +2.25 |
| Chop-gated cross plus Hurst below 0.80, 2-minute bars | ES | 31 | 868 | 23 % | +$5,545 | +$6 | 1.09 | 0.19 | -$11,183 | +$345 | -$96 | +$5,521 | -$4,441 | +0.53 |
| Chop-gated cross plus Hurst below 0.80, 2-minute bars | YM | 30 | 1,230 | 23 % | +$5,575 | +$5 | 1.10 | 0.36 | -$4,496 | +$219 | -$59 | +$1,971 | -$549 | +1.00 |
| Chop-gated cross plus Hurst below 0.80, 2-minute bars | RTY | 30 | 1,467 | 22 % | -$7,624 | -$5 | 0.86 | -0.62 | -$8,995 | +$145 | -$46 | +$981 | -$1,994 | -1.73 |
| Chop-gated cross plus Hurst filter, target 1.5 ATR | NQ | 31 | 357 | 37 % | +$84,889 | +$238 | 2.74 | 1.20 | -$2,749 | +$1,006 | -$218 | +$15,276 | -$904 | +3.46 |
| Chop-gated cross plus Hurst filter, target 2 ATR | NQ | 31 | 356 | 32 % | +$90,423 | +$254 | 2.71 | 1.20 | -$3,653 | +$1,258 | -$219 | +$15,876 | -$904 | +3.46 |
| Chop-gated cross plus Hurst filter, target 4.5 ATR | NQ | 31 | 353 | 21 % | +$84,475 | +$239 | 2.33 | 1.01 | -$5,905 | +$2,025 | -$226 | +$18,956 | -$949 | +2.88 |
| Chop-gated cross plus Hurst filter, target 6 ATR | NQ | 31 | 350 | 20 % | +$88,107 | +$252 | 2.40 | 1.00 | -$6,295 | +$2,126 | -$225 | +$20,711 | -$949 | +2.85 |
| Chop-gated cross plus Hurst filter, target 9 ATR | NQ | 31 | 348 | 19 % | +$92,665 | +$266 | 2.47 | 1.12 | -$6,375 | +$2,323 | -$224 | +$13,871 | -$949 | +3.20 |
| Chop-gated cross plus Hurst, target 12 ATR | NQ | 31 | 872 | 14 % | +$49,839 | +$57 | 1.40 | 0.79 | -$10,098 | +$1,411 | -$165 | +$6,351 | -$4,529 | +2.25 |
| Chop-gated cross plus Hurst, target 12 ATR | ES | 31 | 844 | 15 % | +$24,453 | +$29 | 1.34 | 0.65 | -$10,314 | +$760 | -$99 | +$3,971 | -$4,441 | +1.85 |
| Chop-gated cross plus Hurst, target 6 ATR | NQ | 31 | 888 | 17 % | +$24,236 | +$27 | 1.20 | 0.48 | -$15,415 | +$989 | -$163 | +$6,556 | -$4,529 | +1.36 |
| Chop-gated cross plus Hurst, target 6 ATR | ES | 31 | 864 | 18 % | +$16,374 | +$19 | 1.23 | 0.45 | -$11,975 | +$575 | -$100 | +$6,746 | -$4,441 | +1.28 |
| Chop-gated cross plus Hurst, target 6 ATR | YM | 30 | 1,221 | 15 % | +$3,750 | +$3 | 1.06 | 0.16 | -$6,900 | +$386 | -$64 | +$3,946 | -$1,564 | +0.45 |
| Chop-gated cross plus Hurst, target 6 ATR | RTY | 30 | 1,445 | 15 % | -$4,031 | -$3 | 0.93 | -0.23 | -$7,406 | +$259 | -$49 | +$2,026 | -$1,994 | -0.63 |
| Chop-gated cross plus Hurst, target 9 ATR | NQ | 31 | 880 | 15 % | +$38,258 | +$43 | 1.31 | 0.68 | -$10,036 | +$1,256 | -$165 | +$4,766 | -$4,529 | +1.93 |
| Chop-gated cross plus Hurst, target 9 ATR | NQ | 31 | 880 | 15 % | +$38,258 | +$43 | 1.31 | 0.68 | -$10,036 | +$1,256 | -$165 | +$4,766 | -$4,529 | +1.93 |
| Chop-gated cross plus Hurst, target 9 ATR | ES | 31 | 853 | 16 % | +$22,468 | +$26 | 1.31 | 0.61 | -$13,359 | +$712 | -$99 | +$3,971 | -$4,441 | +1.73 |
| Chop-gated cross plus Hurst, target 9 ATR | ES | 31 | 853 | 16 % | +$22,468 | +$26 | 1.31 | 0.61 | -$13,359 | +$712 | -$99 | +$3,971 | -$4,441 | +1.73 |
| Chop-gated cross plus Hurst, target 9 ATR | YM | 30 | 1,211 | 12 % | +$2,230 | +$2 | 1.03 | 0.09 | -$7,803 | +$480 | -$65 | +$2,351 | -$1,564 | +0.26 |
| Chop-gated cross plus Hurst, target 9 ATR | RTY | 30 | 1,425 | 12 % | -$1,197 | -$1 | 0.98 | -0.06 | -$5,093 | +$362 | -$49 | +$3,036 | -$1,994 | -0.16 |
| Chop-gated cross, all hours | NQ | 31 | 1,569 | 24 % | +$31,505 | +$20 | 1.18 | 0.71 | -$11,979 | +$530 | -$145 | +$4,701 | -$3,319 | +2.03 |
| Chop-gated cross, all hours | ES | 31 | 1,547 | 24 % | +$9,818 | +$6 | 1.09 | 0.26 | -$11,483 | +$325 | -$93 | +$5,521 | -$4,441 | +0.73 |
| Chop-gated cross, entries 18:00-20:00 only | NQ | 31 | 280 | 21 % | +$2,636 | +$9 | 1.10 | 0.18 | -$3,388 | +$483 | -$117 | +$1,776 | -$1,134 | +0.50 |
| Chop-gated cross, entries 18:00-20:00 only | ES | 31 | 265 | 18 % | -$905 | -$3 | 0.94 | -0.12 | -$3,240 | +$303 | -$69 | +$921 | -$504 | -0.33 |
| Chop-gated cross, maximum-loss setting 12 | NQ | 31 | 941 | 34 % | +$11,005 | +$12 | 1.12 | 0.47 | -$7,056 | +$311 | -$143 | +$1,736 | -$559 | +1.34 |
| Chop-gated cross, maximum-loss setting 12 | ES | 31 | 1,493 | 36 % | +$103,608 | +$69 | 1.82 | 1.99 | -$3,367 | +$432 | -$131 | +$5,196 | -$854 | +5.65 |
| Chop-gated cross, maximum-loss setting 12 | YM | 30 | 1,026 | 29 % | -$8,468 | -$8 | 0.73 | -1.56 | -$9,064 | +$76 | -$43 | +$521 | -$144 | -4.37 |
| Chop-gated cross, maximum-loss setting 12 | RTY | 30 | 2,999 | 33 % | +$24,469 | +$8 | 1.19 | 0.87 | -$7,201 | +$159 | -$65 | +$3,716 | -$609 | +2.40 |
| Chop-gated cross, maximum-loss setting 16 | NQ | 31 | 1,140 | 34 % | +$26,888 | +$24 | 1.22 | 0.82 | -$9,448 | +$385 | -$164 | +$2,631 | -$564 | +2.35 |
| Chop-gated cross, maximum-loss setting 16 | ES | 31 | 1,500 | 36 % | +$110,380 | +$74 | 1.87 | 1.97 | -$3,367 | +$444 | -$131 | +$5,521 | -$854 | +5.61 |
| Chop-gated cross, maximum-loss setting 16 | YM | 30 | 1,344 | 30 % | -$13,234 | -$10 | 0.73 | -1.80 | -$13,447 | +$88 | -$51 | +$521 | -$184 | -5.08 |
| Chop-gated cross, maximum-loss setting 16 | RTY | 30 | 3,001 | 33 % | +$25,741 | +$9 | 1.19 | 0.92 | -$7,201 | +$161 | -$65 | +$3,716 | -$609 | +2.53 |
| Chop-gated cross, maximum-loss setting 20 | NQ | 31 | 1,262 | 35 % | +$47,397 | +$38 | 1.33 | 1.19 | -$6,717 | +$440 | -$177 | +$2,631 | -$564 | +3.39 |
| Chop-gated cross, maximum-loss setting 20 | ES | 31 | 1,501 | 36 % | +$110,339 | +$74 | 1.87 | 1.97 | -$3,367 | +$444 | -$131 | +$5,521 | -$854 | +5.60 |
| Chop-gated cross, maximum-loss setting 20 | YM | 30 | 1,587 | 30 % | -$12,191 | -$8 | 0.81 | -1.27 | -$12,633 | +$106 | -$57 | +$551 | -$294 | -3.58 |
| Chop-gated cross, maximum-loss setting 20 | RTY | 30 | 3,001 | 33 % | +$25,741 | +$9 | 1.19 | 0.92 | -$7,201 | +$161 | -$65 | +$3,716 | -$609 | +2.53 |
| Chop-gated cross, maximum-loss setting 25 | NQ | 31 | 1,363 | 35 % | +$73,575 | +$54 | 1.43 | 1.43 | -$8,025 | +$520 | -$193 | +$4,026 | -$684 | +4.06 |
| Chop-gated cross, maximum-loss setting 25 | ES | 31 | 1,502 | 36 % | +$109,310 | +$73 | 1.85 | 1.95 | -$3,367 | +$444 | -$132 | +$5,521 | -$1,029 | +5.55 |
| Chop-gated cross, maximum-loss setting 25 | YM | 30 | 1,792 | 31 % | -$9,487 | -$5 | 0.88 | -0.77 | -$10,358 | +$125 | -$63 | +$701 | -$309 | -2.17 |
| Chop-gated cross, maximum-loss setting 25 | RTY | 30 | 3,001 | 33 % | +$25,741 | +$9 | 1.19 | 0.92 | -$7,201 | +$161 | -$65 | +$3,716 | -$609 | +2.53 |
| Chop-gated cross, maximum-loss setting 30 | NQ | 31 | 1,419 | 35 % | +$106,677 | +$75 | 1.57 | 1.75 | -$8,025 | +$587 | -$204 | +$5,651 | -$684 | +4.97 |
| Chop-gated cross, maximum-loss setting 30 | ES | 31 | 1,502 | 36 % | +$109,310 | +$73 | 1.85 | 1.95 | -$3,367 | +$444 | -$132 | +$5,521 | -$1,029 | +5.55 |
| Chop-gated cross, maximum-loss setting 30 | YM | 30 | 1,925 | 31 % | -$4,822 | -$3 | 0.95 | -0.32 | -$7,998 | +$141 | -$68 | +$1,111 | -$339 | -0.89 |
| Chop-gated cross, maximum-loss setting 30 | RTY | 30 | 3,001 | 33 % | +$25,741 | +$9 | 1.19 | 0.92 | -$7,201 | +$161 | -$65 | +$3,716 | -$609 | +2.53 |
| Chop-gated cross, maximum-loss setting 35 | NQ | 31 | 1,455 | 35 % | +$116,794 | +$80 | 1.58 | 1.77 | -$8,137 | +$619 | -$213 | +$5,651 | -$694 | +5.02 |
| Chop-gated cross, maximum-loss setting 35 | ES | 31 | 1,503 | 36 % | +$112,331 | +$75 | 1.88 | 1.98 | -$3,367 | +$449 | -$132 | +$5,521 | -$1,029 | +5.63 |
| Chop-gated cross, maximum-loss setting 35 | YM | 30 | 2,039 | 32 % | -$3,540 | -$2 | 0.97 | -0.19 | -$10,277 | +$158 | -$75 | +$1,736 | -$689 | -0.52 |
| Chop-gated cross, maximum-loss setting 35 | RTY | 30 | 3,001 | 33 % | +$25,741 | +$9 | 1.19 | 0.92 | -$7,201 | +$161 | -$65 | +$3,716 | -$609 | +2.53 |
| Chop-gated cross, maximum-loss setting 45 | NQ | 31 | 1,487 | 36 % | +$151,702 | +$102 | 1.71 | 1.91 | -$8,025 | +$692 | -$224 | +$8,476 | -$864 | +5.44 |
| Chop-gated cross, maximum-loss setting 45 | ES | 31 | 1,503 | 36 % | +$112,331 | +$75 | 1.88 | 1.98 | -$3,367 | +$449 | -$132 | +$5,521 | -$1,029 | +5.63 |
| Chop-gated cross, maximum-loss setting 45 | YM | 30 | 2,162 | 32 % | +$7,030 | +$3 | 1.06 | 0.31 | -$9,146 | +$182 | -$81 | +$1,736 | -$689 | +0.87 |
| Chop-gated cross, maximum-loss setting 45 | RTY | 30 | 3,001 | 33 % | +$25,741 | +$9 | 1.19 | 0.92 | -$7,201 | +$161 | -$65 | +$3,716 | -$609 | +2.53 |
| Chop-gated cross, maximum-loss setting 60 | NQ | 31 | 1,512 | 36 % | +$168,712 | +$112 | 1.75 | 1.99 | -$8,025 | +$732 | -$232 | +$8,476 | -$1,164 | +5.68 |
| Chop-gated cross, maximum-loss setting 60 | ES | 31 | 1,503 | 36 % | +$112,331 | +$75 | 1.88 | 1.98 | -$3,367 | +$449 | -$132 | +$5,521 | -$1,029 | +5.63 |
| Chop-gated cross, maximum-loss setting 60 | YM | 30 | 2,236 | 32 % | +$19,986 | +$9 | 1.15 | 0.70 | -$10,498 | +$210 | -$86 | +$2,206 | -$689 | +1.96 |
| Chop-gated cross, maximum-loss setting 60 | RTY | 30 | 3,001 | 33 % | +$25,741 | +$9 | 1.19 | 0.92 | -$7,201 | +$161 | -$65 | +$3,716 | -$609 | +2.53 |
| Chop-gated cross, maximum-loss setting 99 | NQ | 31 | 1,514 | 36 % | +$183,724 | +$121 | 1.81 | 1.91 | -$8,025 | +$762 | -$234 | +$16,741 | -$1,729 | +5.45 |
| Chop-gated cross, maximum-loss setting 99 | ES | 31 | 1,503 | 36 % | +$112,331 | +$75 | 1.88 | 1.98 | -$3,367 | +$449 | -$132 | +$5,521 | -$1,029 | +5.63 |
| Chop-gated cross, maximum-loss setting 99 | YM | 30 | 2,289 | 32 % | +$33,345 | +$15 | 1.24 | 0.98 | -$9,837 | +$236 | -$92 | +$3,091 | -$689 | +2.72 |
| Chop-gated cross, maximum-loss setting 99 | RTY | 30 | 3,001 | 33 % | +$25,741 | +$9 | 1.19 | 0.92 | -$7,201 | +$161 | -$65 | +$3,716 | -$609 | +2.53 |
| Chop-gated cross, overnight only | NQ | 31 | 1,306 | 26 % | +$34,252 | +$26 | 1.14 | 0.33 | -$41,696 | +$842 | -$261 | +$12,946 | -$7,259 | +0.95 |
| Chop-gated cross, overnight only | ES | 31 | 1,305 | 27 % | +$41,194 | +$32 | 1.30 | 0.63 | -$14,750 | +$516 | -$144 | +$5,521 | -$8,129 | +1.80 |
| Chop-gated cross, regular hours only | NQ | 31 | 916 | 34 % | +$55,424 | +$61 | 1.15 | 0.40 | -$59,464 | +$1,374 | -$615 | +$13,226 | -$6,624 | +1.14 |
| Chop-gated cross, regular hours only | ES | 31 | 907 | 40 % | +$34,715 | +$38 | 1.15 | 0.43 | -$22,933 | +$727 | -$417 | +$5,209 | -$8,129 | +1.24 |
| Chop-gated cross, stop 0.2 ATR, stop floor lowered | NQ | 31 | 1,603 | 12 % | +$185,280 | +$116 | 3.43 | 2.01 | -$8,979 | +$1,328 | -$54 | +$17,836 | -$819 | +5.71 |
| Chop-gated cross, stop 0.2 ATR, stop floor lowered | ES | 31 | 1,570 | 13 % | +$116,326 | +$74 | 3.53 | 2.11 | -$5,751 | +$784 | -$34 | +$5,584 | -$854 | +5.98 |
| Chop-gated cross, stop 0.2 ATR, stop floor lowered | YM | 30 | 2,414 | 10 % | +$47,447 | +$20 | 1.77 | 1.36 | -$7,858 | +$437 | -$28 | +$5,966 | -$549 | +3.77 |
| Chop-gated cross, stop 0.2 ATR, stop floor lowered | RTY | 30 | 3,181 | 12 % | +$17,485 | +$5 | 1.28 | 0.72 | -$4,288 | +$214 | -$22 | +$3,841 | -$584 | +1.99 |
| Chop-gated cross, stop 0.3 ATR, stop floor lowered | NQ | 31 | 1,597 | 14 % | +$186,029 | +$116 | 3.01 | 2.01 | -$9,630 | +$1,250 | -$67 | +$17,836 | -$819 | +5.70 |
| Chop-gated cross, stop 0.3 ATR, stop floor lowered | ES | 31 | 1,571 | 14 % | +$119,872 | +$76 | 3.28 | 2.15 | -$6,113 | +$791 | -$39 | +$5,584 | -$854 | +6.09 |
| Chop-gated cross, stop 0.3 ATR, stop floor lowered | YM | 30 | 2,415 | 11 % | +$49,453 | +$20 | 1.73 | 1.39 | -$8,007 | +$434 | -$32 | +$5,966 | -$549 | +3.87 |
| Chop-gated cross, stop 0.3 ATR, stop floor lowered | RTY | 30 | 3,190 | 12 % | +$15,709 | +$5 | 1.23 | 0.64 | -$4,613 | +$222 | -$24 | +$3,841 | -$584 | +1.77 |
| Chop-gated cross, stop 0.4 ATR, stop floor lowered | NQ | 31 | 1,587 | 15 % | +$180,954 | +$114 | 2.65 | 1.95 | -$7,530 | +$1,187 | -$82 | +$17,836 | -$819 | +5.54 |
| Chop-gated cross, stop 0.4 ATR, stop floor lowered | ES | 31 | 1,570 | 15 % | +$118,701 | +$76 | 2.95 | 2.13 | -$6,744 | +$751 | -$46 | +$5,584 | -$854 | +6.05 |
| Chop-gated cross, stop 0.4 ATR, stop floor lowered | YM | 30 | 2,407 | 12 % | +$49,570 | +$21 | 1.65 | 1.39 | -$8,018 | +$419 | -$36 | +$5,966 | -$549 | +3.88 |
| Chop-gated cross, stop 0.4 ATR, stop floor lowered | RTY | 30 | 3,187 | 13 % | +$20,086 | +$6 | 1.27 | 0.78 | -$4,882 | +$233 | -$26 | +$3,841 | -$584 | +2.15 |
| Chop-gated cross, stop 0.5 ATR, stop floor lowered | NQ | 31 | 1,579 | 17 % | +$178,781 | +$113 | 2.43 | 1.93 | -$5,507 | +$1,112 | -$96 | +$17,836 | -$819 | +5.50 |
| Chop-gated cross, stop 0.5 ATR, stop floor lowered | ES | 31 | 1,561 | 17 % | +$119,850 | +$77 | 2.74 | 2.14 | -$6,586 | +$706 | -$53 | +$5,934 | -$854 | +6.08 |
| Chop-gated cross, stop 0.5 ATR, stop floor lowered | YM | 30 | 2,388 | 14 % | +$41,261 | +$17 | 1.49 | 1.29 | -$8,413 | +$378 | -$41 | +$3,476 | -$549 | +3.60 |
| Chop-gated cross, stop 0.5 ATR, stop floor lowered | RTY | 30 | 3,177 | 14 % | +$22,681 | +$7 | 1.29 | 0.87 | -$4,727 | +$234 | -$29 | +$3,841 | -$584 | +2.41 |
| Chop-gated cross, stop 0.6 ATR, stop floor lowered | NQ | 31 | 1,563 | 19 % | +$183,099 | +$117 | 2.33 | 1.97 | -$5,813 | +$1,086 | -$108 | +$17,836 | -$819 | +5.60 |
| Chop-gated cross, stop 0.6 ATR, stop floor lowered | ES | 31 | 1,555 | 19 % | +$121,774 | +$78 | 2.60 | 2.10 | -$6,236 | +$678 | -$60 | +$5,934 | -$854 | +5.98 |
| Chop-gated cross, stop 0.6 ATR, stop floor lowered | YM | 30 | 2,375 | 15 % | +$42,522 | +$18 | 1.47 | 1.31 | -$8,708 | +$363 | -$45 | +$3,476 | -$549 | +3.65 |
| Chop-gated cross, stop 0.6 ATR, stop floor lowered | RTY | 30 | 3,169 | 15 % | +$21,132 | +$7 | 1.24 | 0.81 | -$5,217 | +$229 | -$32 | +$3,841 | -$584 | +2.23 |
| Chop-gated cross, stop 0.75 ATR, old stop floor | NQ | 31 | 1,554 | 21 % | +$165,105 | +$106 | 2.03 | 2.05 | -$4,925 | +$1,012 | -$129 | +$9,046 | -$819 | +5.85 |
| Chop-gated cross, stop 0.75 ATR, old stop floor | ES | 31 | 1,534 | 21 % | +$123,595 | +$81 | 2.43 | 2.11 | -$5,468 | +$655 | -$71 | +$5,934 | -$854 | +6.01 |
| Chop-gated cross, stop 0.75 ATR, old stop floor | YM | 30 | 2,353 | 17 % | +$38,505 | +$16 | 1.37 | 1.17 | -$8,788 | +$345 | -$53 | +$3,476 | -$549 | +3.25 |
| Chop-gated cross, stop 0.75 ATR, old stop floor | RTY | 30 | 3,136 | 18 % | +$24,514 | +$8 | 1.25 | 0.92 | -$4,406 | +$219 | -$38 | +$3,841 | -$584 | +2.53 |
| Chop-gated cross, stop 0.75 ATR, stop floor lowered | NQ | 31 | 1,554 | 21 % | +$165,105 | +$106 | 2.03 | 2.05 | -$4,925 | +$1,012 | -$129 | +$9,046 | -$819 | +5.85 |
| Chop-gated cross, stop 0.75 ATR, stop floor lowered | ES | 31 | 1,534 | 21 % | +$123,595 | +$81 | 2.43 | 2.11 | -$5,468 | +$655 | -$71 | +$5,934 | -$854 | +6.01 |
| Chop-gated cross, stop 0.75 ATR, stop floor lowered | YM | 30 | 2,353 | 17 % | +$38,505 | +$16 | 1.37 | 1.17 | -$8,788 | +$345 | -$53 | +$3,476 | -$549 | +3.25 |
| Chop-gated cross, stop 0.75 ATR, stop floor lowered | RTY | 30 | 3,136 | 18 % | +$24,514 | +$8 | 1.25 | 0.92 | -$4,406 | +$219 | -$38 | +$3,841 | -$584 | +2.53 |
| Chop-gated cross, stop 0.75 ATR, target 1.5 ATR | NQ | 31 | 655 | 37 % | +$124,298 | +$190 | 2.41 | 1.51 | -$3,984 | +$875 | -$214 | +$15,276 | -$1,279 | +4.33 |
| Chop-gated cross, stop 0.75 ATR, target 1.5 ATR | ES | 31 | 566 | 36 % | +$84,985 | +$150 | 2.96 | 1.76 | -$2,319 | +$629 | -$120 | +$5,021 | -$891 | +5.08 |
| Chop-gated cross, stop 0.75 ATR, target 1.5 ATR | YM | 30 | 746 | 34 % | +$26,011 | +$35 | 1.55 | 0.93 | -$5,750 | +$290 | -$96 | +$5,141 | -$819 | +2.58 |
| Chop-gated cross, stop 0.75 ATR, target 1.5 ATR | RTY | 30 | 789 | 32 % | +$19,085 | +$24 | 1.50 | 0.84 | -$3,240 | +$224 | -$71 | +$5,636 | -$534 | +2.32 |
| Chop-gated cross, stop 0.75 ATR, target 2 ATR | NQ | 31 | 654 | 31 % | +$122,962 | +$188 | 2.28 | 1.44 | -$7,117 | +$1,074 | -$214 | +$15,876 | -$1,279 | +4.11 |
| Chop-gated cross, stop 0.75 ATR, target 2 ATR | ES | 31 | 565 | 31 % | +$85,626 | +$152 | 2.82 | 1.70 | -$2,696 | +$749 | -$121 | +$5,271 | -$891 | +4.90 |
| Chop-gated cross, stop 0.75 ATR, target 2 ATR | YM | 30 | 744 | 29 % | +$26,744 | +$36 | 1.52 | 0.91 | -$5,725 | +$365 | -$98 | +$5,311 | -$819 | +2.52 |
| Chop-gated cross, stop 0.75 ATR, target 2 ATR | RTY | 30 | 787 | 27 % | +$20,988 | +$27 | 1.52 | 0.87 | -$3,264 | +$284 | -$71 | +$5,836 | -$534 | +2.40 |
| Chop-gated cross, stop 0.75 ATR, target 4.5 ATR | NQ | 31 | 650 | 20 % | +$114,403 | +$176 | 2.01 | 1.17 | -$9,056 | +$1,789 | -$216 | +$18,956 | -$1,279 | +3.35 |
| Chop-gated cross, stop 0.75 ATR, target 4.5 ATR | ES | 31 | 560 | 21 % | +$72,196 | +$129 | 2.35 | 1.39 | -$3,010 | +$1,065 | -$121 | +$6,509 | -$891 | +3.96 |
| Chop-gated cross, stop 0.75 ATR, target 4.5 ATR | YM | 30 | 739 | 19 % | +$30,379 | +$41 | 1.52 | 0.86 | -$6,798 | +$632 | -$98 | +$6,311 | -$819 | +2.40 |
| Chop-gated cross, stop 0.75 ATR, target 4.5 ATR | RTY | 30 | 780 | 19 % | +$27,331 | +$35 | 1.60 | 0.95 | -$4,789 | +$502 | -$72 | +$6,821 | -$534 | +2.62 |
| Chop-gated cross, stop 0.75 ATR, target 6 ATR | NQ | 31 | 646 | 18 % | +$116,834 | +$181 | 2.03 | 1.14 | -$9,457 | +$1,932 | -$215 | +$20,711 | -$1,279 | +3.26 |
| Chop-gated cross, stop 0.75 ATR, target 6 ATR | ES | 31 | 560 | 19 % | +$66,996 | +$120 | 2.23 | 1.36 | -$3,010 | +$1,125 | -$120 | +$6,671 | -$891 | +3.90 |
| Chop-gated cross, stop 0.75 ATR, target 6 ATR | YM | 30 | 735 | 16 % | +$31,475 | +$43 | 1.52 | 0.81 | -$7,546 | +$778 | -$98 | +$6,911 | -$819 | +2.25 |
| Chop-gated cross, stop 0.75 ATR, target 6 ATR | RTY | 30 | 777 | 16 % | +$35,588 | +$46 | 1.77 | 1.08 | -$4,944 | +$648 | -$71 | +$7,451 | -$534 | +3.00 |
| Chop-gated cross, stop 0.75 ATR, target 9 ATR | NQ | 31 | 640 | 16 % | +$99,498 | +$155 | 1.87 | 1.07 | -$10,761 | +$2,097 | -$213 | +$13,871 | -$1,279 | +3.04 |
| Chop-gated cross, stop 0.75 ATR, target 9 ATR | ES | 31 | 557 | 17 % | +$67,946 | +$122 | 2.23 | 1.29 | -$4,331 | +$1,309 | -$119 | +$8,096 | -$891 | +3.70 |
| Chop-gated cross, stop 0.75 ATR, target 9 ATR | YM | 30 | 734 | 15 % | +$32,209 | +$44 | 1.53 | 0.80 | -$7,738 | +$873 | -$98 | +$8,111 | -$819 | +2.22 |
| Chop-gated cross, stop 0.75 ATR, target 9 ATR | RTY | 30 | 771 | 14 % | +$39,286 | +$51 | 1.83 | 1.01 | -$6,191 | +$802 | -$71 | +$8,716 | -$584 | +2.79 |
| Chop-gated cross, stop 1 ATR, stop floor lowered | NQ | 31 | 1,528 | 25 % | +$170,044 | +$111 | 1.91 | 2.08 | -$5,770 | +$940 | -$162 | +$9,046 | -$819 | +5.92 |
| Chop-gated cross, stop 1 ATR, stop floor lowered | ES | 31 | 1,514 | 24 % | +$114,287 | +$75 | 2.11 | 2.10 | -$3,301 | +$597 | -$90 | +$5,584 | -$854 | +5.96 |
| Chop-gated cross, stop 1 ATR, stop floor lowered | YM | 30 | 2,293 | 21 % | +$25,574 | +$11 | 1.22 | 0.85 | -$10,343 | +$295 | -$64 | +$2,556 | -$579 | +2.37 |
| Chop-gated cross, stop 1 ATR, stop floor lowered | RTY | 30 | 3,076 | 21 % | +$22,548 | +$7 | 1.20 | 0.81 | -$5,606 | +$211 | -$47 | +$3,841 | -$584 | +2.24 |
| Cross with chop and Hurst filters, all hours | NQ | 31 | 896 | 25 % | +$26,884 | +$30 | 1.28 | 0.79 | -$8,089 | +$550 | -$140 | +$4,701 | -$1,409 | +2.25 |
| Cross with chop and Hurst filters, all hours | ES | 31 | 868 | 23 % | +$5,545 | +$6 | 1.09 | 0.19 | -$11,183 | +$345 | -$96 | +$5,521 | -$4,441 | +0.53 |
| Cross with chop and Hurst filters, overnight only | NQ | 31 | 736 | 26 % | +$5,551 | +$8 | 1.03 | 0.06 | -$52,775 | +$920 | -$319 | +$12,946 | -$7,259 | +0.18 |
| Cross with chop and Hurst filters, overnight only | ES | 31 | 702 | 27 % | +$33,006 | +$47 | 1.43 | 0.69 | -$9,397 | +$580 | -$151 | +$5,521 | -$4,141 | +1.97 |
| Cross with chop and Hurst filters, regular hours only | NQ | 31 | 590 | 34 % | +$74,782 | +$127 | 1.38 | 0.72 | -$22,399 | +$1,364 | -$503 | +$12,946 | -$4,769 | +2.04 |
| Cross with chop and Hurst filters, regular hours only | ES | 31 | 563 | 36 % | +$19,234 | +$34 | 1.16 | 0.34 | -$9,880 | +$690 | -$338 | +$5,209 | -$6,566 | +0.97 |
| Cross with Hurst filter, entries 18:00-20:00 only | NQ | 31 | 162 | 19 % | -$700 | -$4 | 0.95 | -0.08 | -$4,316 | +$422 | -$105 | +$1,381 | -$404 | -0.22 |
| Cross with Hurst filter, entries 18:00-20:00 only | ES | 31 | 159 | 17 % | -$945 | -$6 | 0.89 | -0.16 | -$2,315 | +$298 | -$68 | +$846 | -$266 | -0.46 |
| Cross with Hurst filter, no target, all hours | NQ | 31 | 861 | 13 % | +$59,908 | +$70 | 1.49 | 0.76 | -$12,591 | +$1,657 | -$163 | +$12,946 | -$4,529 | +2.17 |
| Cross with Hurst filter, no target, all hours | ES | 31 | 839 | 14 % | +$23,723 | +$28 | 1.33 | 0.56 | -$8,463 | +$835 | -$99 | +$5,209 | -$4,441 | +1.60 |
| Cross with Hurst filter, no target, overnight only | NQ | 31 | 716 | 18 % | +$21,900 | +$31 | 1.12 | 0.22 | -$47,699 | +$1,599 | -$301 | +$12,946 | -$7,259 | +0.63 |
| Cross with Hurst filter, no target, overnight only | ES | 31 | 686 | 20 % | +$35,657 | +$52 | 1.45 | 0.71 | -$9,506 | +$843 | -$144 | +$5,209 | -$4,141 | +2.03 |
| Cross with Hurst filter, target 12 ATR, all hours | NQ | 31 | 872 | 14 % | +$49,839 | +$57 | 1.40 | 0.79 | -$10,098 | +$1,411 | -$165 | +$6,351 | -$4,529 | +2.25 |
| Cross with Hurst filter, target 12 ATR, all hours | ES | 31 | 844 | 15 % | +$24,453 | +$29 | 1.34 | 0.65 | -$10,314 | +$760 | -$99 | +$3,971 | -$4,441 | +1.85 |
| Cross with Hurst filter, target 12 ATR, entries 18:00-20:00 only | NQ | 31 | 159 | 9 % | +$7,782 | +$49 | 1.52 | 0.40 | -$3,494 | +$1,519 | -$104 | +$2,911 | -$404 | +1.13 |
| Cross with Hurst filter, target 12 ATR, entries 18:00-20:00 only | ES | 31 | 158 | 9 % | +$4,821 | +$31 | 1.50 | 0.33 | -$2,909 | +$1,040 | -$68 | +$3,371 | -$266 | +0.93 |
| Cross with Hurst filter, target 12 ATR, overnight only | NQ | 31 | 724 | 19 % | +$21,563 | +$30 | 1.12 | 0.23 | -$45,246 | +$1,475 | -$305 | +$12,946 | -$7,259 | +0.64 |
| Cross with Hurst filter, target 12 ATR, overnight only | ES | 31 | 689 | 21 % | +$41,408 | +$60 | 1.53 | 0.84 | -$9,506 | +$818 | -$145 | +$5,209 | -$4,141 | +2.39 |
| Cross with Hurst filter, target 15 ATR, all hours | NQ | 31 | 868 | 13 % | +$51,500 | +$59 | 1.42 | 0.76 | -$10,616 | +$1,540 | -$165 | +$7,936 | -$4,529 | +2.16 |
| Cross with Hurst filter, target 15 ATR, all hours | ES | 31 | 843 | 14 % | +$26,757 | +$32 | 1.37 | 0.68 | -$9,335 | +$811 | -$99 | +$4,221 | -$4,441 | +1.94 |
| Cross with Hurst filter, target 15 ATR, overnight only | NQ | 31 | 721 | 18 % | +$19,935 | +$28 | 1.11 | 0.21 | -$48,439 | +$1,556 | -$302 | +$12,946 | -$7,259 | +0.58 |
| Cross with Hurst filter, target 15 ATR, overnight only | ES | 31 | 688 | 21 % | +$40,137 | +$58 | 1.51 | 0.80 | -$9,506 | +$838 | -$145 | +$5,209 | -$4,141 | +2.29 |
| Cross with Hurst filter, target 20 ATR, all hours | NQ | 31 | 866 | 13 % | +$57,723 | +$67 | 1.47 | 0.79 | -$12,591 | +$1,652 | -$164 | +$7,711 | -$4,529 | +2.26 |
| Cross with Hurst filter, target 20 ATR, all hours | ES | 31 | 842 | 14 % | +$26,974 | +$32 | 1.38 | 0.66 | -$8,460 | +$834 | -$99 | +$3,971 | -$4,441 | +1.88 |
| Cross with Hurst filter, target 20 ATR, overnight only | NQ | 31 | 719 | 17 % | +$22,398 | +$31 | 1.13 | 0.23 | -$47,616 | +$1,611 | -$301 | +$12,946 | -$7,259 | +0.65 |
| Cross with Hurst filter, target 20 ATR, overnight only | ES | 31 | 687 | 20 % | +$39,441 | +$57 | 1.50 | 0.78 | -$9,506 | +$845 | -$144 | +$5,209 | -$4,141 | +2.24 |
| Cross with Hurst filter, target 9 ATR, all hours | NQ | 31 | 880 | 15 % | +$38,258 | +$43 | 1.31 | 0.68 | -$10,036 | +$1,256 | -$165 | +$4,766 | -$4,529 | +1.93 |
| Cross with Hurst filter, target 9 ATR, all hours | ES | 31 | 853 | 16 % | +$22,468 | +$26 | 1.31 | 0.61 | -$13,359 | +$712 | -$99 | +$3,971 | -$4,441 | +1.73 |
| Cross with Hurst filter, target 9 ATR, entries 18:00-20:00 only | NQ | 31 | 159 | 11 % | +$6,402 | +$40 | 1.43 | 0.36 | -$3,936 | +$1,249 | -$104 | +$2,556 | -$404 | +1.03 |
| Cross with Hurst filter, target 9 ATR, entries 18:00-20:00 only | ES | 31 | 158 | 10 % | +$2,396 | +$15 | 1.25 | 0.20 | -$3,259 | +$808 | -$68 | +$2,534 | -$266 | +0.56 |
| Cross with Hurst filter, target 9 ATR, overnight only | NQ | 31 | 726 | 19 % | +$15,886 | +$22 | 1.09 | 0.17 | -$47,570 | +$1,402 | -$305 | +$12,946 | -$7,259 | +0.48 |
| Cross with Hurst filter, target 9 ATR, overnight only | ES | 31 | 692 | 22 % | +$38,408 | +$56 | 1.49 | 0.79 | -$9,472 | +$777 | -$146 | +$5,209 | -$4,141 | +2.26 |
| Cross with Hurst filter, target 9 ATR, regular hours only | NQ | 31 | 587 | 30 % | +$70,939 | +$121 | 1.35 | 0.67 | -$19,995 | +$1,562 | -$486 | +$12,946 | -$4,769 | +1.92 |
| Cross with Hurst filter, target 9 ATR, regular hours only | ES | 31 | 561 | 34 % | +$21,930 | +$39 | 1.18 | 0.38 | -$11,015 | +$761 | -$331 | +$5,209 | -$6,566 | +1.10 |
| Cross without chop gate on crude oil, 2-minute bars | CL | 59 | 74,506 | 21 % | -$666,264 | -$9 | 0.83 | -4.15 | -$669,366 | +$205 | -$66 | +$7,286 | -$24,334 | -10.22 |
| Cross without chop gate on crude oil, 5-minute bars | CL | 59 | 30,867 | 22 % | -$298,261 | -$10 | 0.87 | -2.14 | -$299,942 | +$299 | -$98 | +$14,666 | -$6,014 | -5.27 |
| Cross without chop gate, all hours | NQ | 31 | 38,740 | 20 % | -$241,650 | -$6 | 0.94 | -1.32 | -$256,735 | +$479 | -$126 | +$5,026 | -$6,284 | -3.80 |
| Cross without chop gate, all hours | ES | 31 | 40,275 | 17 % | -$279,157 | -$7 | 0.88 | -2.66 | -$280,071 | +$288 | -$69 | +$5,521 | -$4,441 | -7.67 |
| Cross without chop gate, entries 18:00-20:00 only | NQ | 31 | 3,099 | 19 % | -$16,294 | -$5 | 0.93 | -0.45 | -$20,752 | +$371 | -$92 | +$2,516 | -$1,134 | -1.28 |
| Cross without chop gate, entries 18:00-20:00 only | ES | 31 | 3,383 | 16 % | -$29,564 | -$9 | 0.80 | -1.38 | -$30,440 | +$228 | -$53 | +$1,834 | -$504 | -4.02 |
| Cross without chop gate, overnight only | NQ | 31 | 26,440 | 22 % | -$130,256 | -$5 | 0.96 | -0.38 | -$191,038 | +$578 | -$165 | +$35,881 | -$17,804 | -1.08 |
| Cross without chop gate, overnight only | ES | 31 | 27,762 | 19 % | -$265,268 | -$10 | 0.88 | -1.35 | -$269,217 | +$360 | -$96 | +$6,846 | -$22,279 | -3.86 |
| Cross without chop gate, regular hours only | NQ | 31 | 13,353 | 25 % | -$113,735 | -$9 | 0.97 | -0.34 | -$170,104 | +$985 | -$333 | +$16,681 | -$14,454 | -0.99 |
| Cross without chop gate, regular hours only | ES | 31 | 13,449 | 24 % | -$21,902 | -$2 | 0.99 | -0.12 | -$83,411 | +$571 | -$182 | +$6,846 | -$8,129 | -0.34 |
| EMA 8/21 cross without chop gate, 2-minute bars | NQ | 31 | 29,329 | 33 % | -$77,124 | -$3 | 0.98 | -0.40 | -$116,180 | +$429 | -$213 | +$5,651 | -$734 | -1.15 |
| EMA 8/21 cross without chop gate, 2-minute bars | ES | 31 | 30,759 | 31 % | -$167,583 | -$5 | 0.93 | -1.62 | -$168,107 | +$250 | -$119 | +$2,821 | -$854 | -4.66 |
| EMA 8/21 cross without chop gate, 2-minute bars | YM | 30 | 29,241 | 32 % | -$173,319 | -$6 | 0.90 | -2.46 | -$176,076 | +$162 | -$85 | +$1,736 | -$689 | -6.94 |
| EMA 8/21 cross without chop gate, 2-minute bars | RTY | 30 | 31,349 | 32 % | -$233,859 | -$7 | 0.87 | -3.26 | -$234,556 | +$153 | -$82 | +$3,101 | -$609 | -9.14 |
| EMA 8/21 cross, Choppiness below 38.2, 2-minute bars | NQ | 31 | 1,455 | 35 % | +$116,794 | +$80 | 1.58 | 1.77 | -$8,137 | +$619 | -$213 | +$5,651 | -$694 | +5.02 |
| EMA 8/21 cross, Choppiness below 38.2, 2-minute bars | ES | 31 | 1,451 | 35 % | +$65,238 | +$45 | 1.56 | 1.72 | -$3,372 | +$358 | -$125 | +$3,559 | -$854 | +4.88 |
| EMA 8/21 cross, Choppiness below 38.2, 2-minute bars | YM | 30 | 2,189 | 32 % | +$10,033 | +$5 | 1.08 | 0.41 | -$8,880 | +$190 | -$83 | +$1,736 | -$689 | +1.15 |
| EMA 8/21 cross, Choppiness below 38.2, 2-minute bars | RTY | 30 | 2,989 | 33 % | +$18,199 | +$6 | 1.14 | 0.72 | -$6,612 | +$151 | -$64 | +$3,101 | -$609 | +1.98 |
| Random market entry all hours, target 12 ATR (control) | NQ | 31 | 28,733 | 10 % | -$171,432 | -$6 | 0.95 | -0.63 | -$235,856 | +$1,056 | -$128 | +$13,001 | -$4,909 | -1.82 |
| Random market entry all hours, target 12 ATR (control) | ES | 31 | 29,781 | 9 % | -$316,541 | -$11 | 0.84 | -2.19 | -$326,292 | +$635 | -$73 | +$9,071 | -$2,141 | -6.31 |
| Random market entry all hours, target 3 ATR (control) | NQ | 31 | 34,508 | 19 % | -$368,447 | -$11 | 0.90 | -2.21 | -$396,817 | +$485 | -$127 | +$5,606 | -$4,909 | -6.31 |
| Random market entry all hours, target 3 ATR (control) | ES | 31 | 34,873 | 17 % | -$401,757 | -$12 | 0.81 | -4.40 | -$406,710 | +$286 | -$72 | +$6,621 | -$2,141 | -12.60 |
| Random market entry all hours, target 9 ATR (control) | NQ | 31 | 30,092 | 11 % | -$258,451 | -$9 | 0.92 | -1.05 | -$303,972 | +$968 | -$128 | +$14,681 | -$4,909 | -3.01 |
| Random market entry all hours, target 9 ATR (control) | ES | 31 | 31,032 | 9 % | -$321,120 | -$10 | 0.84 | -2.33 | -$327,542 | +$590 | -$73 | +$6,809 | -$2,141 | -6.72 |
| Random market entry on crude oil, 2-minute bars (control) | CL | 59 | 54,794 | 17 % | -$690,240 | -$13 | 0.76 | -4.60 | -$695,707 | +$230 | -$64 | +$18,096 | -$6,334 | -11.31 |
| Random market entry on crude oil, 5-minute bars (control) | CL | 59 | 24,398 | 20 % | -$225,664 | -$9 | 0.88 | -1.56 | -$233,719 | +$333 | -$95 | +$18,526 | -$8,874 | -3.77 |
| Random market entry, stop 0.75 ATR, target 3 (control) | NQ | 31 | 34,508 | 19 % | -$368,447 | -$11 | 0.90 | -2.21 | -$396,817 | +$485 | -$127 | +$5,606 | -$4,909 | -6.31 |
| Random market entry, stop 0.75 ATR, target 3 (control) | ES | 31 | 34,873 | 17 % | -$401,757 | -$12 | 0.81 | -4.40 | -$406,710 | +$286 | -$72 | +$6,621 | -$2,141 | -12.60 |
| Random market entry, stop 0.75 ATR, target 9 (control) | NQ | 31 | 30,092 | 11 % | -$258,451 | -$9 | 0.92 | -1.05 | -$303,972 | +$968 | -$128 | +$14,681 | -$4,909 | -3.01 |
| Random market entry, stop 0.75 ATR, target 9 (control) | ES | 31 | 31,032 | 9 % | -$321,120 | -$10 | 0.84 | -2.33 | -$327,542 | +$590 | -$73 | +$6,809 | -$2,141 | -6.72 |
| Random market entry, target 12 ATR, all hours (control) | NQ | 31 | 28,733 | 10 % | -$171,432 | -$6 | 0.95 | -0.63 | -$235,856 | +$1,056 | -$128 | +$13,001 | -$4,909 | -1.82 |
| Random market entry, target 12 ATR, all hours (control) | ES | 31 | 29,781 | 9 % | -$316,541 | -$11 | 0.84 | -2.19 | -$326,292 | +$635 | -$73 | +$9,071 | -$2,141 | -6.31 |
| Random market entry, target 12 ATR, overnight only (control) | NQ | 31 | 20,988 | 11 % | -$367,237 | -$17 | 0.88 | -1.12 | -$392,766 | +$1,146 | -$168 | +$17,221 | -$20,554 | -3.21 |
| Random market entry, target 12 ATR, overnight only (control) | ES | 31 | 22,150 | 10 % | -$396,957 | -$18 | 0.81 | -1.81 | -$416,743 | +$709 | -$103 | +$16,134 | -$23,216 | -5.22 |
| Random market entry, target 20 ATR, all hours (control) | NQ | 31 | 27,123 | 10 % | -$212,930 | -$8 | 0.93 | -0.77 | -$270,291 | +$1,138 | -$128 | +$12,931 | -$4,909 | -2.20 |
| Random market entry, target 20 ATR, all hours (control) | ES | 31 | 28,289 | 8 % | -$312,540 | -$11 | 0.83 | -2.03 | -$318,550 | +$674 | -$73 | +$9,484 | -$2,141 | -5.90 |
| Random market entry, target 20 ATR, overnight only (control) | NQ | 31 | 19,713 | 11 % | -$348,178 | -$18 | 0.88 | -1.06 | -$369,021 | +$1,255 | -$170 | +$17,221 | -$20,554 | -3.04 |
| Random market entry, target 20 ATR, overnight only (control) | ES | 31 | 21,016 | 10 % | -$358,831 | -$17 | 0.82 | -1.62 | -$385,600 | +$753 | -$104 | +$16,134 | -$23,216 | -4.67 |
| Random market entry, target 3 ATR, all hours (control) | NQ | 31 | 34,508 | 19 % | -$368,447 | -$11 | 0.90 | -2.21 | -$396,817 | +$485 | -$127 | +$5,606 | -$4,909 | -6.31 |
| Random market entry, target 3 ATR, all hours (control) | ES | 31 | 34,873 | 17 % | -$401,757 | -$12 | 0.81 | -4.40 | -$406,710 | +$286 | -$72 | +$6,621 | -$2,141 | -12.60 |
| Random market entry, target 3 ATR, overnight only (control) | NQ | 31 | 24,656 | 20 % | -$336,681 | -$14 | 0.89 | -1.15 | -$344,398 | +$568 | -$160 | +$21,706 | -$14,704 | -3.29 |
| Random market entry, target 3 ATR, overnight only (control) | ES | 31 | 25,447 | 18 % | -$339,942 | -$13 | 0.83 | -1.71 | -$380,398 | +$367 | -$98 | +$9,521 | -$23,216 | -4.90 |
| Random market entry, target 3 ATR, regular hours only (control) | NQ | 31 | 12,405 | 25 % | -$47,192 | -$4 | 0.98 | -0.16 | -$85,494 | +$949 | -$325 | +$17,596 | -$10,624 | -0.45 |
| Random market entry, target 3 ATR, regular hours only (control) | ES | 31 | 12,884 | 23 % | -$138,203 | -$11 | 0.92 | -0.79 | -$165,993 | +$552 | -$181 | +$7,809 | -$7,841 | -2.25 |
| Random market entry, target 9 ATR, all hours (control) | NQ | 31 | 30,092 | 11 % | -$258,451 | -$9 | 0.92 | -1.05 | -$303,972 | +$968 | -$128 | +$14,681 | -$4,909 | -3.01 |
| Random market entry, target 9 ATR, all hours (control) | ES | 31 | 31,032 | 9 % | -$321,120 | -$10 | 0.84 | -2.33 | -$327,542 | +$590 | -$73 | +$6,809 | -$2,141 | -6.72 |
| Random market entry, target 9 ATR, overnight only (control) | NQ | 31 | 21,933 | 12 % | -$287,228 | -$13 | 0.91 | -0.91 | -$323,901 | +$1,046 | -$162 | +$17,221 | -$20,554 | -2.59 |
| Random market entry, target 9 ATR, overnight only (control) | ES | 31 | 23,000 | 11 % | -$348,265 | -$15 | 0.83 | -1.64 | -$366,217 | +$652 | -$100 | +$16,134 | -$23,216 | -4.71 |
| Random market entry, target 9 ATR, regular hours only (control) | NQ | 31 | 10,950 | 21 % | +$86,514 | +$8 | 1.03 | 0.26 | -$60,486 | +$1,328 | -$334 | +$17,596 | -$10,624 | +0.75 |
| Random market entry, target 9 ATR, regular hours only (control) | ES | 31 | 11,779 | 19 % | -$90,155 | -$8 | 0.95 | -0.47 | -$98,780 | +$759 | -$185 | +$7,809 | -$7,116 | -1.36 |


## L0008 · Laguerre RSI threshold-cross family

*entry · NQ; ES; YM; RTY · 5-min with 15-min gate · closed: no edge · 2026-09 · replay engine*

![Laguerre RSI threshold cross: buy when the 5-minute line crosses up through 0.2](../charts/L0008.svg)

**Idea.** Enter when the 5-minute Laguerre RSI crosses a threshold (up through 0.2, 0.5 or 0.8, or across the 15-minute line), gated by the 15-minute reading; variants added SPY or QQQ flow gates and a washout short against the higher timeframe.

**Test.** A causal Python simulation on NQ and ES 2021-08 to 2026-08 with hour-matched placebos, position blocking and period splits; then the full multi-timeframe configuration in the replay engine over 122 windows.

**Result.** First pass showed +$80 to +$117 a trade on NQ longs. Against an hour-matched placebo no cell reached z 2 and ES did not replicate; with position blocking the edges fell to +$16 to +$61 (z under 1). The pure 15-minute context is a coin flip, so the apparent value was hour selection. Flow gates did not rescue it. Replay engine, full configuration: NQ -$0.68 a contract, ES +$8.22 (under one tick), YM -$1.3, RTY -$9.4.

**Verdict.** Null; the family stays retired.

**Replay runs.** Every replay-engine run tied to this idea, computed for this edition: one contract a trade, after $3.98 a round trip, whole trade list. "Windows" is the number of contract periods in the list. See the README for the definitions. The viewer (`index.html`) shows a board and an equity curve for each row.

| Run | Market | Windows | Trades | Wins | Net P&L | $ a trade | Profit factor | Sharpe | Max drawdown | Avg win | Avg loss | Largest win | Largest loss | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Laguerre RSI multi-timeframe cross rule, 2-minute chart, four index futures | NQ | 31 | 5,667 | 35 % | -$1,145 | $0 | 1.00 | -0.01 | -$92,699 | +$739 | -$396 | +$5,611 | -$5,034 | -0.02 |
| Laguerre RSI multi-timeframe cross rule, 2-minute chart, four index futures | ES | 31 | 5,555 | 34 % | +$45,641 | +$8 | 1.06 | 0.59 | -$16,126 | +$428 | -$210 | +$6,334 | -$3,404 | +1.70 |
| Laguerre RSI multi-timeframe cross rule, 2-minute chart, four index futures | YM | 30 | 5,860 | 34 % | -$7,408 | -$1 | 0.99 | -0.13 | -$23,559 | +$313 | -$160 | +$3,141 | -$769 | -0.36 |
| Laguerre RSI multi-timeframe cross rule, 2-minute chart, four index futures | RTY | 30 | 4,965 | 33 % | -$46,556 | -$9 | 0.91 | -1.02 | -$48,035 | +$283 | -$153 | +$1,576 | -$1,544 | -2.78 |
| Random limit entries around the clock (control) | NQ | 31 | 34,333 | 39 % | -$424,710 | -$12 | 0.87 | -3.45 | -$428,377 | +$215 | -$158 | +$1,796 | -$4,909 | -9.84 |
| Random limit entries around the clock (control) | ES | 31 | 35,071 | 37 % | -$339,083 | -$10 | 0.83 | -4.30 | -$345,480 | +$131 | -$93 | +$1,571 | -$2,141 | -12.32 |
| Random limit entries around the clock (control) | YM | 30 | 30,486 | 37 % | -$290,814 | -$10 | 0.75 | -6.92 | -$292,445 | +$78 | -$61 | +$726 | -$3,239 | -19.41 |
| Random limit entries around the clock (control) | RTY | 30 | 30,619 | 36 % | -$301,189 | -$10 | 0.75 | -6.84 | -$301,295 | +$81 | -$61 | +$1,241 | -$2,424 | -19.07 |
| Random limit entries matched to the regular-hours session (control) | NQ | 31 | 10,193 | 42 % | -$133,468 | -$13 | 0.91 | -1.38 | -$138,348 | +$333 | -$259 | +$1,041 | -$4,909 | -3.94 |
| Random limit entries matched to the regular-hours session (control) | ES | 31 | 10,442 | 40 % | -$103,884 | -$10 | 0.89 | -1.72 | -$107,884 | +$200 | -$151 | +$1,571 | -$1,504 | -4.91 |
| Random limit entries matched to the regular-hours session (control) | YM | 30 | 8,649 | 41 % | -$70,818 | -$8 | 0.86 | -2.37 | -$73,120 | +$119 | -$96 | +$416 | -$524 | -6.64 |
| Random limit entries matched to the regular-hours session (control) | RTY | 30 | 9,953 | 40 % | -$99,463 | -$10 | 0.84 | -2.75 | -$101,757 | +$130 | -$102 | +$1,241 | -$659 | -7.63 |


## L0009 · Laguerre-RSI multi-timeframe 3-minute ES short

*entry · ES; RTY · 3-min · closed: costs eat the edge · 2026-09 · replay engine*

*As reported, not re-verified: 23 trades*

**Idea.** A Laguerre-RSI multi-timeframe entry on 3-minute bars; the ES short slice and the RTY long runner slice were read separately.

**Test.** Forward trades on a simulated account 2026-05-01 to 2026-07-21 (23 ES short trades), then the same settings run in the replay engine over 122 windows against a session-matched placebo.

**Result.** Forward ES short on a simulated account: +$79 a trade, positive in all three months, on only 23 trades; the RTY long runner decayed from +$1,100 a trade in May to -$688 in July. Replay engine, same settings: NQ -$0.68 a contract, ES +$8.22 (less than one tick of spread), YM -$1.3, RTY -$9.4, and no inverse cell.

**Verdict.** The forward slice was too thin to mean anything; the full-history replay-engine run earns less than a tick, and the family stays decommissioned.

**Replay runs.** Every replay-engine run tied to this idea, computed for this edition: one contract a trade, after $3.98 a round trip, whole trade list. "Windows" is the number of contract periods in the list. See the README for the definitions. The viewer (`index.html`) shows a board and an equity curve for each row.

| Run | Market | Windows | Trades | Wins | Net P&L | $ a trade | Profit factor | Sharpe | Max drawdown | Avg win | Avg loss | Largest win | Largest loss | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Laguerre-RSI multi-timeframe entry, retired settings, 2-minute chart | NQ | 31 | 5,667 | 35 % | -$1,145 | $0 | 1.00 | -0.01 | -$92,699 | +$739 | -$396 | +$5,611 | -$5,034 | -0.02 |
| Laguerre-RSI multi-timeframe entry, retired settings, 2-minute chart | ES | 31 | 5,555 | 34 % | +$45,641 | +$8 | 1.06 | 0.59 | -$16,126 | +$428 | -$210 | +$6,334 | -$3,404 | +1.70 |
| Laguerre-RSI multi-timeframe entry, retired settings, 2-minute chart | YM | 30 | 5,860 | 34 % | -$7,408 | -$1 | 0.99 | -0.13 | -$23,559 | +$313 | -$160 | +$3,141 | -$769 | -0.36 |
| Laguerre-RSI multi-timeframe entry, retired settings, 2-minute chart | RTY | 30 | 4,965 | 33 % | -$46,556 | -$9 | 0.91 | -1.02 | -$48,035 | +$283 | -$153 | +$1,576 | -$1,544 | -2.78 |
| Random limit entries, 09:36-15:48, matched bracket (control) | NQ | 31 | 10,193 | 42 % | -$133,468 | -$13 | 0.91 | -1.38 | -$138,348 | +$333 | -$259 | +$1,041 | -$4,909 | -3.94 |
| Random limit entries, 09:36-15:48, matched bracket (control) | ES | 31 | 10,442 | 40 % | -$103,884 | -$10 | 0.89 | -1.72 | -$107,884 | +$200 | -$151 | +$1,571 | -$1,504 | -4.91 |
| Random limit entries, 09:36-15:48, matched bracket (control) | YM | 30 | 8,649 | 41 % | -$70,818 | -$8 | 0.86 | -2.37 | -$73,120 | +$119 | -$96 | +$416 | -$524 | -6.64 |
| Random limit entries, 09:36-15:48, matched bracket (control) | RTY | 30 | 9,953 | 40 % | -$99,463 | -$10 | 0.84 | -2.75 | -$101,757 | +$130 | -$102 | +$1,241 | -$659 | -7.63 |
| Random limit entries, all hours, matched bracket (control) | NQ | 31 | 34,333 | 39 % | -$424,710 | -$12 | 0.87 | -3.45 | -$428,377 | +$215 | -$158 | +$1,796 | -$4,909 | -9.84 |
| Random limit entries, all hours, matched bracket (control) | ES | 31 | 35,071 | 37 % | -$339,083 | -$10 | 0.83 | -4.30 | -$345,480 | +$131 | -$93 | +$1,571 | -$2,141 | -12.32 |
| Random limit entries, all hours, matched bracket (control) | YM | 30 | 30,486 | 37 % | -$290,814 | -$10 | 0.75 | -6.92 | -$292,445 | +$78 | -$61 | +$726 | -$3,239 | -19.41 |
| Random limit entries, all hours, matched bracket (control) | RTY | 30 | 30,619 | 36 % | -$301,189 | -$10 | 0.75 | -6.84 | -$301,295 | +$81 | -$61 | +$1,241 | -$2,424 | -19.07 |


## L0010 · Parabolic SAR flip entry

*entry · NQ; ES; YM; RTY · 5-min and 15-min · closed: no edge · 2026-09*

![Parabolic SAR flip: buy when the stop-and-reverse line flips from above price to below it](../charts/L0010.svg)

**Idea.** Enter when the parabolic stop-and-reverse indicator flips side.

**Test.** 72 cells on NQ and ES against a market-entry placebo with a grid of stops, then replication on YM and RTY.

**Result.** NQ longs were under 2 ticks over the best placebo and ES showed nothing; the single residue (NQ 15-minute long, +0.95 tick) did not replicate on YM or RTY, where all cells were within 1.2 ticks of placebo.

**Verdict.** No edge, as implemented here.

## L0011 · Volume-weighted average slope entry

*entry · ES; CL · 1-min, 2-min chart · closed: no edge · 2026-09*

![Average-slope entry: buy when the 1-minute volume-weighted average turns up with a higher 15-minute average as the target](../charts/L0011.svg)

**Idea.** Go long when the slope of the 1-minute volume-weighted average turned up within the last 5 bars, the 15-minute average sits above it as a target, and there is at least 1.3 average true ranges of room.

**Test.** A backtest of the retired strategy families, run on 2026-09-09, against random entries.

**Result.** Recorded as a retired family: no retired family beat a random entry.

**Verdict.** Retired.

## L0012 · 5-minute moving-average cross near VWAP entry

*entry · NQ; ES · 5-min · closed: no edge · 2026-10*

![Average cross near VWAP: buy when two moving averages cross up close to the session VWAP, stop under VWAP](../charts/L0012.svg)

**Idea.** Enter on a 5-minute volume-weighted moving-average cross that happens within half a standard deviation of the session VWAP when the 30-minute trend agrees, stop under VWAP; the author manages the exit.

**Test.** Pre-registered test with a stand-in exit of twice the risk or 60 minutes, against 20 random entries.

**Result.** NQ -$21 a contract in the training span and -$60 in the test span; ES -$31 and -$9. It beats 1 of 20 random runs on NQ and 11 of 20 on ES, and reaches a profit equal to its risk less often than random.

**Verdict.** The conditions select midday chop; fails.

## L0013 · Keltner squeeze release breakout

*entry · NQ; ES · 5-min and 15-min · closed: no edge · 2026-10 · bar or data study*

*As reported, not re-verified: 38 trades*

![Squeeze release: buy the bar a tight squeeze ends with momentum up, exit on a close back through the average](../charts/L0013.svg)

**Idea.** A squeeze is when the Bollinger bands (20 bars, 2 standard deviations) sit inside the Keltner channel (20-bar EMA plus or minus 1.5 ATR). Enter on the bar the squeeze releases after at least 6 squeezed bars, in the direction of momentum, with a stop of 2.5 ATR and one of three exits (60 minutes, close back through the 20-bar EMA, or hold to 15:55).

**Test.** NQ and ES 1-minute tape 2018-10 to 2026-09 resampled to 5- and 15-minute bars, 12 cells, each against 20 seeds of same-side random entries at the same hour.

**Result.** 0 of 12 cells passed as implemented here. The 5-minute releases were worse than random (NQ -$46 to -$87 a contract). The 15-minute NQ cells made +$54 to +$92 a contract on about 38 trades a year but with day-clustered t below 0.9 and 3 to 5 of 8 years positive, while random entries made +$17 to +$47 over the same holds; ES was negative.

**Verdict.** The squeeze release adds nothing beyond market drift; closed.

## L0014 · Pairwise alignment of fast (5-minute and under) signals

*gate · NQ; ES · 5-min and under · closed: no edge · 2026-10*

**Idea.** Take a fast strategy's entry only when another fast strategy is already in a trade the same way.

**Test.** All configurations of 5 minutes or less as both anchor and follower, 8,774 pairs, against a shifted null census.

**Result.** 3 pairs passed on both symbols against 1 in the null census; no hub and no mutual pair.

**Verdict.** No more than chance; fast signals do not confirm each other.

## L0015 · Resting stop order at the outer band

*entry · NQ; ES · 1-min and 3-min · closed: no edge · 2026-10*

![Band join: a buy stop order rests at the outer ATR band and fills when a forming bar reaches it](../charts/L0015.svg)

**Idea.** Join a move with a stop order resting at the 2.5 ATR or outer band while the bar is still forming.

**Test.** Bar bounds and a tick-path test on NQ and ES.

**Result.** NQ -$63 to -$46 a trade and ES -$64 to -$55 on bar bounds; on ticks the join makes -$13.3 (gross -$9.3), its mirror -$10.7 and its inverse -$9.8.

**Verdict.** The worst cell of the band family: a resting stop at the band buys every wick.

## L0016 · Slope continuation, slope rides and dip-onset entries

*entry · NQ; ES; YM; RTY · 1-, 5- and 15-min · closed: no edge · 2026-10*

![Dip onset: buy when the 1-minute average slope turns against an up-trend that the 5- and 15-minute slopes still support](../charts/L0016.svg)

**Idea.** Enter with the 1- and 5-minute volume-weighted average slopes after a 1.5 ATR stretch; or gate fast entries on the 1-minute slope and ride until it fades; or buy the onset of a dip state (1-minute against, 5- and 15-minute with), with or without a wick bar.

**Test.** NQ 2018-26 with same-hour controls, plus replication on ES, YM and RTY.

**Result.** Continuation: 7,829 signals, profit factor 0.99 to 1.04, 0 of 6 against controls. Slope rides: 0 of 16, -$10 to -$40 a contract. Dip onset: 1 of 12 on NQ and 0 of 9 on replication. Wick inside the dip: 0 of 6.

**Verdict.** None is a trigger; the dip is context only.

## L0017 · Stacked-averages cross long

*entry · NQ; ES; YM; RTY · intraday · closed: no edge · 2026-10 · replay engine*

![Stacked averages: buy when the fast volume-weighted average pulls a set distance above the slower one](../charts/L0017.svg)

**Idea.** Long only: enter when a fast volume-weighted average on short bars rises a set, volatility-scaled distance above a volume-weighted average from a longer bar size, one signal per episode.

**Test.** Snapshot simulation, a three-quarter platform replay, a 122-window replay-engine census, replay-engine placebo audits, another trader's replication and a 20-seed random-entry check.

**Result.** The first simulation said +$87 a trade; the platform replay returned -$25.10 over 938 trades because the runner exit closed the whole position. With a wide bracket the replay-engine census made +$41.73 a trade gross on 24,747 trades and one audit put NQ +6.44 ticks over a single matched random entry. The other trader's data gives +$30 and +$83 a trade but random longs with the same bracket make +$22 and +$64, so it beats only 12 and 14 of 20 runs; the author's own check from 2023 gives +$61 against +$41 random, 12 of 20.

**Verdict.** Positive on NQ but not separable from a random long with the same wide bracket; nothing on ES, YM or RTY.

**Replay runs.** Every replay-engine run tied to this idea, computed for this edition: one contract a trade, after $3.98 a round trip, whole trade list. "Windows" is the number of contract periods in the list. See the README for the definitions. The viewer (`index.html`) shows a board and an equity curve for each row.

| Run | Market | Windows | Trades | Wins | Net P&L | $ a trade | Profit factor | Sharpe | Max drawdown | Avg win | Avg loss | Largest win | Largest loss | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Stacked-averages cross long, all hours, ES, matched-control rerun | ES | 31 | 5,275 | 40 % | +$99,555 | +$19 | 1.07 | 0.56 | -$30,315 | +$763 | -$468 | +$21,721 | -$6,529 | +1.59 |
| Stacked-averages cross long, all hours, NQ, matched-control rerun | NQ | 31 | 5,106 | 41 % | +$287,548 | +$56 | 1.12 | 0.91 | -$40,821 | +$1,306 | -$826 | +$34,851 | -$6,084 | +2.58 |
| Stacked-averages cross long, all hours, single-target bracket, four markets | NQ | 31 | 6,231 | 40 % | +$217,746 | +$35 | 1.09 | 0.87 | -$43,105 | +$1,068 | -$662 | +$11,636 | -$9,829 | +2.47 |
| Stacked-averages cross long, all hours, single-target bracket, four markets | ES | 31 | 6,403 | 39 % | +$45,166 | +$7 | 1.03 | 0.31 | -$34,924 | +$614 | -$374 | +$6,971 | -$6,104 | +0.89 |
| Stacked-averages cross long, all hours, single-target bracket, four markets | YM | 30 | 5,862 | 38 % | +$14,869 | +$3 | 1.01 | 0.14 | -$42,621 | +$453 | -$275 | +$4,611 | -$4,059 | +0.40 |
| Stacked-averages cross long, all hours, single-target bracket, four markets | RTY | 30 | 6,157 | 38 % | -$5,750 | -$1 | 0.99 | -0.07 | -$32,920 | +$373 | -$234 | +$3,891 | -$2,779 | -0.19 |
| Stacked-averages cross long, regular hours, ES, matched-control rerun | ES | 31 | 2,057 | 42 % | +$54,901 | +$27 | 1.08 | 0.39 | -$25,726 | +$917 | -$609 | +$21,721 | -$6,529 | +1.10 |
| Stacked-averages cross long, regular hours, NQ, matched-control rerun | NQ | 31 | 2,032 | 43 % | +$131,088 | +$65 | 1.11 | 0.55 | -$30,769 | +$1,555 | -$1,054 | +$34,851 | -$4,169 | +1.57 |
| Stacked-averages cross long, wide bracket, all hours, fast bars | NQ | 31 | 5,106 | 41 % | +$287,548 | +$56 | 1.12 | 0.91 | -$40,821 | +$1,306 | -$826 | +$34,851 | -$6,084 | +2.58 |
| Stacked-averages cross long, wide bracket, all hours, fast bars | ES | 31 | 5,275 | 40 % | +$99,555 | +$19 | 1.07 | 0.56 | -$30,315 | +$763 | -$468 | +$21,721 | -$6,529 | +1.59 |
| Stacked-averages cross long, wide bracket, regular hours only | NQ | 31 | 2,032 | 43 % | +$131,088 | +$65 | 1.11 | 0.55 | -$30,769 | +$1,555 | -$1,054 | +$34,851 | -$4,169 | +1.57 |
| Stacked-averages cross long, wide bracket, regular hours only | ES | 31 | 2,057 | 42 % | +$54,901 | +$27 | 1.08 | 0.39 | -$25,726 | +$917 | -$609 | +$21,721 | -$6,529 | +1.10 |
| Exactly bracket-matched random long, all hours, ES (control) | ES | 31 | 9,241 | 38 % | +$132,796 | +$14 | 1.05 | 0.54 | -$47,798 | +$786 | -$453 | +$21,321 | -$6,991 | +1.53 |
| Exactly bracket-matched random long, all hours, NQ (control) | NQ | 31 | 8,886 | 40 % | +$173,554 | +$20 | 1.04 | 0.39 | -$94,848 | +$1,337 | -$859 | +$33,816 | -$10,889 | +1.11 |
| Exactly bracket-matched random long, regular hours, ES (control) | ES | 31 | 3,813 | 39 % | +$76,787 | +$20 | 1.05 | 0.39 | -$47,463 | +$1,011 | -$613 | +$21,321 | -$6,991 | +1.11 |
| Exactly bracket-matched random long, regular hours, NQ (control) | NQ | 31 | 3,729 | 40 % | +$22,589 | +$6 | 1.01 | 0.07 | -$146,099 | +$1,721 | -$1,139 | +$33,816 | -$10,889 | +0.19 |
| Random-entry control, all hours, fast bars (control) | NQ | 31 | 22,026 | 23 % | -$86,633 | -$4 | 0.98 | -0.24 | -$180,718 | +$1,064 | -$325 | +$9,246 | -$2,779 | -0.70 |
| Random-entry control, all hours, fast bars (control) | ES | 31 | 22,736 | 21 % | -$205,614 | -$9 | 0.94 | -1.03 | -$221,317 | +$637 | -$184 | +$6,859 | -$4,591 | -2.96 |
| Random-entry control, regular hours only, fast bars (control) | NQ | 31 | 6,385 | 28 % | +$60,308 | +$9 | 1.02 | 0.21 | -$107,902 | +$1,525 | -$580 | +$9,246 | -$2,249 | +0.61 |
| Random-entry control, regular hours only, fast bars (control) | ES | 31 | 6,709 | 26 % | +$2,898 | $0 | 1.00 | 0.02 | -$54,933 | +$908 | -$314 | +$7,559 | -$3,229 | +0.05 |


## L0018 · Trend-side pullback scalps in sloped channels

*entry · NQ; ES · 5-min · closed: no edge · 2026-10*

*As reported, not re-verified: 600 trades · 60 % wins*

![Channel pullback: in a rising regression channel, buy the pullback to the centre line](../charts/L0018.svg)

**Idea.** In a sloped regression channel, buy the pullback to the centre line with the slope.

**Test.** 4 entry forms by 3 brackets with higher-timeframe agreement, 50 and 100 bars.

**Result.** NQ about -$10 to -$30 a trade at 500 to 600 trades a year with 60 % winners on the scalp bracket; ES negative.

**Verdict.** Fails.

## L0019 · Volume-weighted average dip entry (1-minute dips into the 5-minute)

*entry · NQ; ES; YM; RTY · 1-, 5- and 15-min VWMA · closed: no edge · 2026-10*

![Average dip: in an up-trend, buy when the 1-minute average dips into the 5-minute average](../charts/L0019.svg)

**Idea.** With the 15- and 5-minute volume-weighted averages rising and well separated, buy when the 1-minute average dips into the 5-minute one; follow-ups bought the recovery bar or the 1-minute cross back above.

**Test.** Four symbols with a 1.5 ATR stop and a flat at 15:55, against 20 random minutes in the same background.

**Result.** NQ +$4, ES -$6, YM +$20, RTY -$17 a trade, pooled day t 0.03; a random minute in the same background makes +$111 on NQ, so the rule beats 0 of 20. The recovery bar and the cross back were better (NQ +$39 and +$113) but still fail pooled (day t 0.9 and 1.1). The rising-averages background is positive in all 30 settings on NQ and ES, whatever the average used.

**Verdict.** Fail: the dip marks the trend stalling; the value is the momentum background, not the entry.

## L0020 · Clean-touch EMA pullback (forum setup)

*entry · NQ; MNQ · 5-min · closed: no edge · 2026-11 · bar or data study*

![Clean-touch pullback: in an up-trend, buy a bar that touches the EMA 20 and closes back above it](../charts/L0020.svg)

**Idea.** With the trend (EMA 20 against EMA 50 and its slope), buy a pullback that touches the EMA 20 or EMA 50 and closes back on the trend side, by first, second or later touch, with three exits.

**Test.** NQ 5-minute bars 2019 to 2026, 18 cells.

**Result.** 0 of 18 pass; everything lies between -$3 and +$2.6 a micro, and no touch number is better (the best, a second touch of the EMA 20, is +$0.39).

**Verdict.** Closed.

## L0021 · First break out of chop vs second move; low-pace joins

*study · NQ; MNQ · 1-second grid on the 1-min average · closed: no edge · 2026-11*

*As reported, not re-verified: 47.3 % wins*

**Idea.** Join a move when price first breaks 1 ATR away from the 1-minute volume-weighted average, or prefer the second and later breaks on the same side; also fade breakouts that occur on low volume pace.

**Test.** 53,548 mechanical breakouts on NQ ticks 2023-01 to 2026-11 (942 days) with target equal to stop, plus the author's own joins as a side check.

**Result.** First breaks won 47.3% and lost 0.90 point, second breaks 47.2% and -0.93, third and later 47.9% and -0.79, against a break-even near 55.7%: no difference in either half. Fading low-pace breakouts lost 0.74 point with no positive bin. The author's own joins did better on second moves, but the difference came from the author's exits and reversed under a hands-off bracket.

**Verdict.** No rule either way; low pace on a join means skip, not fade.

## L0022 · Pullback join (trend-side mirror of a volume-pace fade rule)

*entry · NQ · 1-min · closed: no edge · 2026-11*

*As reported, not re-verified: 72,780 trades*

![Pullback join: buy a small pullback while price is stretched above its 1-minute average](../charts/L0022.svg)

**Idea.** With price 1 to 2 ATR on the trend side of the 1-minute average and pulled back 0.25 to 0.5 ATR from the recent high, join the trend once the counter-trend volume pace is spent; optional filter that the 15-minute trend line is rising.

**Test.** 890,000 NQ signals, 288 cells of entry, target and filter in the 1 to 2 ATR band, pre-stated.

**Result.** Headline -$1.55 a contract on 72,780 trades all hours and -$1.79 in the regular-hours scope; 0 of 288 cells above zero by two standard errors (about 6 expected by chance). Bands 0.5 to 1 and 2 to 3 ATR were no better.

**Verdict.** The join version is not where an edge is; the volume-pace mechanic has no direction on either side of the average.

## L0023 · Breakdown short under the EMA

*entry · NQ; MNQ · 1-min · closed: one market regime only · 2026-12 · replay engine*

*As reported, not re-verified: 33 % wins*

![Breakdown short: sell a low-volume close under the 21-bar EMA, below the value-area high](../charts/L0023.svg)

**Idea.** Short only: close under the 21-bar EMA with a falling volume-weighted average, under the value-area high, on below-average bar volume, with a 1.5 ATR stop and 3.0 ATR target.

**Test.** Replay-engine trade lists in regular hours at every ATR: 10,799 trades 2019-24 and 2,178 trades 2025-26, by year and by market state.

**Result.** 2019-24 lost $0.54 plus or minus 0.55 per MNQ and 2025-26 made +$1.07 plus or minus 1.48, overall -$0.27; win rate 33%. It made +$7.03 on down days and lost $8.20 on up days, and by year it paid in falling years only. The entry census had it at -$5 to -$9 a contract at all hours.

**Verdict.** About zero, a bet on falling markets; it never passed a test bar.

**Replay runs.** Every replay-engine run tied to this idea, computed for this edition: one contract a trade, after $3.98 a round trip, whole trade list. "Windows" is the number of contract periods in the list. See the README for the definitions. The viewer (`index.html`) shows a board and an equity curve for each row.

| Run | Market | Windows | Trades | Wins | Net P&L | $ a trade | Profit factor | Sharpe | Max drawdown | Avg win | Avg loss | Largest win | Largest loss | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Breakdown short alone, all hours, 2-minute bars | NQ | 25 | 51,427 | 31 % | -$183,364 | -$4 | 0.98 | -0.57 | -$234,270 | +$528 | -$238 | +$12,066 | -$4,314 | -1.62 |
| Breakdown short alone, all hours, 2-minute bars | ES | 25 | 53,824 | 29 % | -$410,782 | -$8 | 0.92 | -2.36 | -$426,767 | +$312 | -$137 | +$5,134 | -$2,929 | -6.42 |
| Breakdown short alone, all hours, 2-minute bars | YM | 25 | 55,174 | 30 % | -$377,653 | -$7 | 0.90 | -3.31 | -$379,832 | +$202 | -$96 | +$3,091 | -$1,164 | -9.20 |
| Breakdown short alone, all hours, 2-minute bars | RTY | 24 | 53,961 | 30 % | -$449,980 | -$8 | 0.85 | -4.94 | -$451,967 | +$163 | -$80 | +$1,916 | -$1,664 | -13.65 |
| Breakdown short alone, all hours, 2-minute bars, four markets | NQ | 7 | 13,599 | 31 % | -$4,934 | $0 | 1.00 | -0.04 | -$63,060 | +$482 | -$215 | +$3,371 | -$724 | -0.11 |
| Breakdown short alone, all hours, 2-minute bars, four markets | ES | 7 | 16,197 | 28 % | -$155,414 | -$10 | 0.87 | -2.47 | -$161,310 | +$234 | -$105 | +$1,996 | -$579 | -6.46 |
| Breakdown short alone, all hours, 2-minute bars, four markets | YM | 6 | 12,894 | 30 % | -$94,968 | -$7 | 0.87 | -2.18 | -$97,684 | +$172 | -$84 | +$1,111 | -$274 | -5.75 |
| Breakdown short alone, all hours, 2-minute bars, four markets | RTY | 7 | 14,330 | 30 % | -$109,213 | -$8 | 0.89 | -2.45 | -$112,432 | +$203 | -$96 | +$1,916 | -$409 | -5.46 |
| Breakdown short alone, all hours, 3-minute bars | NQ | 25 | 35,034 | 31 % | -$120,415 | -$3 | 0.98 | -0.37 | -$219,872 | +$639 | -$298 | +$10,186 | -$4,314 | -1.05 |
| Breakdown short alone, all hours, 3-minute bars | ES | 25 | 36,442 | 30 % | -$313,877 | -$9 | 0.93 | -1.79 | -$324,241 | +$377 | -$172 | +$6,984 | -$3,641 | -4.86 |
| Breakdown short alone, all hours, 3-minute bars | YM | 25 | 36,651 | 31 % | -$259,721 | -$7 | 0.91 | -2.26 | -$270,444 | +$244 | -$119 | +$2,271 | -$1,474 | -6.29 |
| Breakdown short alone, all hours, 3-minute bars | RTY | 24 | 35,977 | 30 % | -$300,268 | -$8 | 0.88 | -3.26 | -$301,241 | +$202 | -$100 | +$3,161 | -$1,044 | -8.95 |

