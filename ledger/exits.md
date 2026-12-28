# Exits and trade management

23 rejected ideas. Columns and units are explained in the README.

## L0240 · Exit matched to dip depth

*exit · NQ; ES · n/a · closed: one market regime only · 2026-07 · early quick simulation*

*As reported, not re-verified: 67 trades*

![Depth-matched exit: after a deep dip, use a wider stop and trail the trade on a moving average](../charts/L0240.svg)

**Idea.** Use the depth of the price dip before the curl as a variance dial: quick fixed target on shallow dips, wider stop and a volume-weighted moving-average trail only on deep flushes.

**Test.** Simulation texture study, then one ES replay quarter with the depth logic built in.

**Result.** Dips under 0.25 ATR win 54 %; dips of 3 ATR or more win 45 % but 38 % of them run 2 ATR or more. On deep flushes the fixed bracket makes -$23.5 a trade and the armed trail +$6.7; on shallow dips the fixed target makes +$29.5 and the trail -$0.4. The ES replay of a bear-market quarter lost $166.79 a trade on 67 trades with the runner legs losing more.

**Verdict.** A real description of variance, but the depth logic did not save the strategy in a falling market.

## L0241 · Cancelling limit orders unfilled after 15 seconds

*gate · ES; NQ · n/a · closed: no edge · 2026-08*

*As reported, not re-verified: 47.3 % wins*

**Idea.** Cancel any entry limit order that has not filled within 15 seconds, on the idea that slow fills are worse.

**Test.** Simulated accounts with the cancel rule matched signal by signal to control accounts without it, five clean pairs.

**Result.** Trades that were kept fill the same as the control (-$53.39 against -$52.43 a trade). Trades the cancel rule removed were better: -$2.11 a trade with 47.3 % wins against 42 %.

**Verdict.** Backwards: fast fills are the adversely selected ones. It only saved money by cutting volume on a losing set of trades.

## L0242 · Price zone as a take-profit

*exit · NQ · n/a · closed: no edge · 2026-08*

*As reported, not re-verified: 25,920 trades*

![Zone as a target: take profit when the trade reaches the next price zone](../charts/L0242.svg)

**Idea.** Take profit when a flow-disagreement trade reaches the next higher-timeframe price zone, or only when price touches the zone and closes back away from it.

**Zones.** Higher-timeframe zones, two kinds: narrow price bands where the wicks of several earlier hourly candles ended at about the same price, and wider bands built the same way from daily highs and lows. [How zones are built](../zones.md)

**Test.** 25,920 trades with identical entries and walk-forward zones.

**Result.** Baseline exit +$19.4 a trade; take-profit at the level -$13.4 (win rate up to 51.4 %, dollars down); take-profit on a rejection +$15.1.

**Verdict.** The last open use of the zones; holding beats both, so zones are closed as entry condition, trigger and target.

## L0243 · Risk-reward limit walk-down on level entries

*gate · NQ; ES; YM; RTY · n/a · closed: no edge · 2026-08 · replay engine*

![Limit walk-down: lower the buy limit until the trade meets a maximum risk-to-reward ratio](../charts/L0243.svg)

**Idea.** Before entering, walk the limit price down until the trade meets a maximum risk-to-reward ratio, or skip the trade if it cannot.

**Test.** Replay-engine arms on the level-entry path: no ratio, skip only, and adjust at several ratios.

**Result.** All arms are within about $1 to $2 a contract of each other on all four symbols; a ratio of 0.5 only changes how many trades are taken.

**Verdict.** No effect; the existing setting stays and the knob is closed.

**Replay runs.** Every replay-engine run tied to this idea, computed for this edition: one contract a trade, after $3.98 a round trip, whole trade list. "Windows" is the number of contract periods in the list. See the README for the definitions. The viewer (`index.html`) shows a board and an equity curve for each row.

| Run | Market | Windows | Trades | Wins | Net P&L | $ a trade | Profit factor | Sharpe | Max drawdown | Avg win | Avg loss | Largest win | Largest loss | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Level entry with no risk-reward limit | NQ | 31 | 6,884 | 46 % | -$158,423 | -$23 | 0.87 | -1.73 | -$159,989 | +$340 | -$326 | +$1,846 | -$744 | -4.96 |
| Level entry with no risk-reward limit | ES | 31 | 6,748 | 51 % | -$73,757 | -$11 | 0.91 | -1.28 | -$78,086 | +$205 | -$237 | +$1,096 | -$1,491 | -3.67 |
| Level entry with no risk-reward limit | YM | 30 | 4,905 | 47 % | -$42,837 | -$9 | 0.87 | -1.70 | -$48,135 | +$121 | -$124 | +$741 | -$214 | -4.77 |
| Level entry with no risk-reward limit | RTY | 30 | 5,312 | 49 % | -$41,727 | -$8 | 0.89 | -1.30 | -$45,866 | +$130 | -$141 | +$576 | -$549 | -3.61 |
| Level entry, limit walked down to 0.5 risk-reward | NQ | 31 | 2,646 | 33 % | -$51,151 | -$19 | 0.86 | -1.09 | -$62,962 | +$375 | -$210 | +$1,846 | -$719 | -3.12 |
| Level entry, limit walked down to 0.5 risk-reward | ES | 31 | 1,232 | 30 % | -$12,391 | -$10 | 0.89 | -0.56 | -$14,804 | +$277 | -$135 | +$971 | -$754 | -1.60 |
| Level entry, limit walked down to 0.5 risk-reward | YM | 30 | 1,525 | 32 % | -$10,920 | -$7 | 0.88 | -0.77 | -$14,168 | +$157 | -$86 | +$611 | -$214 | -2.13 |
| Level entry, limit walked down to 0.5 risk-reward | RTY | 30 | 1,507 | 33 % | -$7,588 | -$5 | 0.91 | -0.57 | -$10,938 | +$151 | -$80 | +$516 | -$439 | -1.57 |
| Level entry, limit walked down to 1.0 risk-reward | NQ | 31 | 6,164 | 43 % | -$140,953 | -$23 | 0.87 | -1.64 | -$142,274 | +$354 | -$312 | +$1,846 | -$744 | -4.68 |
| Level entry, limit walked down to 1.0 risk-reward | ES | 31 | 4,178 | 44 % | -$62,716 | -$15 | 0.88 | -1.35 | -$65,823 | +$243 | -$217 | +$996 | -$1,491 | -3.85 |
| Level entry, limit walked down to 1.0 risk-reward | YM | 30 | 4,029 | 44 % | -$35,230 | -$9 | 0.87 | -1.49 | -$40,247 | +$133 | -$120 | +$741 | -$214 | -4.17 |
| Level entry, limit walked down to 1.0 risk-reward | RTY | 30 | 4,098 | 45 % | -$36,145 | -$9 | 0.88 | -1.34 | -$37,839 | +$138 | -$130 | +$576 | -$534 | -3.73 |
| Level entry, limit walked down to 2.0 risk-reward | NQ | 31 | 6,882 | 46 % | -$158,985 | -$23 | 0.87 | -1.74 | -$160,450 | +$340 | -$326 | +$1,846 | -$744 | -4.98 |
| Level entry, limit walked down to 2.0 risk-reward | ES | 31 | 6,658 | 51 % | -$72,374 | -$11 | 0.91 | -1.27 | -$77,350 | +$207 | -$236 | +$1,096 | -$1,491 | -3.62 |
| Level entry, limit walked down to 2.0 risk-reward | YM | 30 | 4,911 | 47 % | -$43,426 | -$9 | 0.87 | -1.72 | -$48,449 | +$121 | -$124 | +$741 | -$214 | -4.83 |
| Level entry, limit walked down to 2.0 risk-reward | RTY | 30 | 5,291 | 49 % | -$40,863 | -$8 | 0.89 | -1.28 | -$45,229 | +$130 | -$141 | +$576 | -$534 | -3.56 |
| Level entry, limit walked down to 3.0 risk-reward | NQ | 31 | 6,889 | 46 % | -$160,578 | -$23 | 0.87 | -1.76 | -$162,144 | +$340 | -$326 | +$1,846 | -$744 | -5.02 |
| Level entry, limit walked down to 3.0 risk-reward | ES | 31 | 6,747 | 51 % | -$72,241 | -$11 | 0.91 | -1.26 | -$77,284 | +$205 | -$237 | +$1,096 | -$1,491 | -3.60 |
| Level entry, limit walked down to 3.0 risk-reward | YM | 30 | 4,917 | 47 % | -$43,770 | -$9 | 0.86 | -1.73 | -$48,793 | +$121 | -$124 | +$741 | -$214 | -4.86 |
| Level entry, limit walked down to 3.0 risk-reward | RTY | 30 | 5,311 | 49 % | -$40,248 | -$8 | 0.89 | -1.26 | -$44,387 | +$130 | -$141 | +$576 | -$534 | -3.49 |
| Level entry, skip trades above 1.4, no walk-down | NQ | 31 | 6,119 | 45 % | -$127,424 | -$21 | 0.87 | -1.63 | -$134,436 | +$324 | -$301 | +$1,166 | -$709 | -4.66 |
| Level entry, skip trades above 1.4, no walk-down | ES | 31 | 4,956 | 48 % | -$76,950 | -$16 | 0.88 | -1.48 | -$80,662 | +$232 | -$246 | +$1,096 | -$1,491 | -4.24 |
| Level entry, skip trades above 1.4, no walk-down | YM | 30 | 3,601 | 48 % | -$22,287 | -$6 | 0.89 | -1.19 | -$24,512 | +$108 | -$112 | +$741 | -$194 | -3.33 |
| Level entry, skip trades above 1.4, no walk-down | RTY | 30 | 4,600 | 48 % | -$31,838 | -$7 | 0.90 | -1.10 | -$37,700 | +$134 | -$138 | +$576 | -$534 | -3.05 |
| Level entry, limit walked down to 1.4 risk-reward (base rule) | NQ | 31 | 6,775 | 45 % | -$157,500 | -$23 | 0.87 | -1.74 | -$158,778 | +$343 | -$324 | +$1,846 | -$744 | -4.97 |
| Level entry, limit walked down to 1.4 risk-reward (base rule) | ES | 31 | 5,972 | 49 % | -$72,656 | -$12 | 0.90 | -1.32 | -$80,045 | +$219 | -$235 | +$1,096 | -$1,491 | -3.79 |
| Level entry, limit walked down to 1.4 risk-reward (base rule) | YM | 30 | 4,804 | 47 % | -$41,600 | -$9 | 0.87 | -1.66 | -$46,883 | +$123 | -$124 | +$741 | -$214 | -4.66 |
| Level entry, limit walked down to 1.4 risk-reward (base rule) | RTY | 30 | 5,101 | 48 % | -$39,557 | -$8 | 0.89 | -1.28 | -$44,709 | +$131 | -$138 | +$576 | -$534 | -3.57 |


## L0244 · Hold scalping entries until the tape flow turns

*exit · NQ; ES; YM; RTY · 5-min flow bars on 2- to 5-min entries · closed: no edge · 2026-09 · replay engine*

![Flow-turn exit: hold a short-hold entry until the tape-flow lines cross against the trade](../charts/L0244.svg)

**Idea.** Keep the entries of four short-hold strategies (EMA-21 key-bar pullback, the author's pullback longs, the Laguerre RSI zone curl and the key-bar retrace) but replace their tight brackets with a long hold that ends when the 5-minute SPY, QQQ or IWM signed tape flow crosses against the trade, or at the close, with a protective stop of 2 ATR.

**Test.** Replay-engine entries 2018 to 2026-09 on four index futures, flow-exit arm and hold-to-close arm, each compared with the engine baseline and with 20 seeds of random same-hour entries held the same way.

**Result.** All eight tests failed. Flow exit: EMA-21 -$4.38, the author's pullback +$0.97 (random also +$0.97), Laguerre curl -$24.70, key-bar retrace -$14.75 a contract. Hold to close lifted the author's pullback to +$28.64 from a -$2.60 baseline, but random entries held the same way made +$16.42 (beats 14 of 20 seeds).

**Verdict.** No entry of the four beats random entries held the same way; long holds help only by riding market drift, which the random control gets too.

## L0245 · Immediate entry vs resting limit at the signal close

*study · NQ; ES; YM; RTY · 5-min and 15-min · closed: no edge · 2026-09*

**Idea.** Enter at market on the signal instead of resting a limit order at the signal bar's close.

**Test.** Both entry modes run on every explicit-bracket entry with placebo margins.

**Result.** Fills rose 5 to 8% and profit per contract stayed within 1 tick; placebo margins were unchanged within 0.3 tick.

**Verdict.** Entry mode is inert for these entries.

## L0246 · Probe, confirm, then scale in (replay-engine test)

*sizing · NQ · 1-min technique, tested to 30-min · closed: no edge · 2026-09 · replay engine*

**Idea.** Enter a small probe, add to full size once the trade has moved 0.2 ATR in favour within 30 seconds, cut it if it has not, with a 7-minute time limit.

**Test.** A pre-registered replay-engine campaign on three host entries (a random limit entry as control, a key-bar flip and a breakout), six arms, 22 of 22 jobs.

**Result.** The mechanical lift on the random host was +$12.55 to +$18.33 a contract; net of that the key-bar flip lost -$14.17 to -$28.98. The key-bar flip as it stood made +$68.89 a contract and beat every scaled arm; the 30-second cut cost -$29.78 and the 7-minute clock left +$8.92.

**Verdict.** Nothing clears the placebo host; the confirmation reads nothing and the scale-in is only bet sizing.

**Replay runs.** Every replay-engine run tied to this idea, computed for this edition: one contract a trade, after $3.98 a round trip, whole trade list. "Windows" is the number of contract periods in the list. See the README for the definitions. The viewer (`index.html`) shows a board and an equity curve for each row.

| Run | Market | Windows | Trades | Wins | Net P&L | $ a trade | Profit factor | Sharpe | Max drawdown | Avg win | Avg loss | Largest win | Largest loss | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inverted 10-bar channel breakout, 30-second cut only, no add | NQ | 22 | 10,231 | 41 % | -$158,604 | -$16 | 0.95 | -0.67 | -$203,892 | +$705 | -$514 | +$6,366 | -$16,059 | -1.57 |
| Inverted 10-bar channel breakout, probe 1 then 3 with 7-minute clock | NQ | 22 | 14,482 | 49 % | -$1,473,472 | -$102 | 0.42 | -10.29 | -$1,473,519 | +$149 | -$341 | +$6,056 | -$16,059 | -25.38 |
| Inverted 10-bar channel breakout, probe 1 then 3, break-even off | NQ | 22 | 7,089 | 35 % | -$768,606 | -$108 | 0.71 | -3.20 | -$771,902 | +$777 | -$585 | +$11,294 | -$16,059 | -7.67 |
| Inverted 10-bar channel breakout, probe 1 then 3, break-even on | NQ | 22 | 7,089 | 34 % | -$767,694 | -$108 | 0.69 | -3.63 | -$770,224 | +$710 | -$528 | +$10,919 | -$16,059 | -8.72 |
| Inverted 10-bar channel breakout, probe 1 then 5, break-even on | NQ | 22 | 7,089 | 33 % | -$884,788 | -$125 | 0.68 | -3.71 | -$887,969 | +$782 | -$578 | +$13,104 | -$16,059 | -8.92 |
| Key-bar midpoint flip, 30-second cut only, no add | NQ | 22 | 1,092 | 46 % | +$42,984 | +$39 | 1.22 | 0.96 | -$15,431 | +$483 | -$332 | +$2,911 | -$2,514 | +2.29 |
| Key-bar midpoint flip, probe 1 then 3 with 7-minute clock | NQ | 22 | 1,113 | 47 % | -$33,455 | -$30 | 0.82 | -0.94 | -$33,455 | +$292 | -$313 | +$2,911 | -$2,069 | -2.22 |
| Key-bar midpoint flip, probe 1 then 3, break-even off | NQ | 22 | 988 | 42 % | -$10,954 | -$11 | 0.95 | -0.19 | -$19,741 | +$506 | -$388 | +$6,054 | -$7,374 | -0.46 |
| Key-bar midpoint flip, probe 1 then 3, break-even on | NQ | 22 | 988 | 42 % | -$15,456 | -$16 | 0.93 | -0.28 | -$20,109 | +$484 | -$380 | +$6,054 | -$6,539 | -0.67 |
| Key-bar midpoint flip, probe 1 then 5, break-even on | NQ | 22 | 988 | 42 % | -$23,694 | -$24 | 0.90 | -0.39 | -$25,261 | +$510 | -$408 | +$7,033 | -$7,845 | -0.92 |
| Inverted 10-bar channel breakout, as it stands (base rule) | NQ | 22 | 5,345 | 61 % | -$353,288 | -$66 | 0.90 | -1.08 | -$392,372 | +$992 | -$1,699 | +$7,541 | -$30,574 | -2.52 |
| Key-bar midpoint flip, as it stands (base rule) | NQ | 22 | 1,012 | 54 % | +$70,822 | +$70 | 1.24 | 1.27 | -$13,851 | +$672 | -$627 | +$2,911 | -$2,514 | +3.04 |
| Random limit entry, 30-second cut only, no add (control) | NQ | 22 | 2,545 | 33 % | -$52,614 | -$21 | 0.89 | -0.86 | -$61,355 | +$494 | -$278 | +$2,796 | -$1,489 | -2.04 |
| Random limit entry, as it stands (control) | NQ | 22 | 2,531 | 36 % | -$10,833 | -$4 | 0.98 | -0.14 | -$45,405 | +$716 | -$409 | +$2,916 | -$1,554 | -0.33 |
| Random limit entry, probe 1 then 3 with 7-minute clock (control) | NQ | 22 | 2,547 | 45 % | -$181,127 | -$71 | 0.48 | -4.69 | -$181,140 | +$144 | -$245 | +$2,081 | -$1,489 | -11.21 |
| Random limit entry, probe 1 then 3, break-even off (control) | NQ | 22 | 2,460 | 32 % | -$182,134 | -$74 | 0.72 | -1.78 | -$184,709 | +$607 | -$387 | +$16,916 | -$6,524 | -4.23 |
| Random limit entry, probe 1 then 3, break-even on (control) | NQ | 22 | 2,460 | 31 % | -$180,487 | -$73 | 0.72 | -1.82 | -$182,844 | +$594 | -$375 | +$16,916 | -$6,026 | -4.32 |
| Random limit entry, probe 1 then 5, break-even on (control) | NQ | 22 | 2,460 | 31 % | -$207,787 | -$84 | 0.70 | -1.81 | -$210,756 | +$654 | -$413 | +$19,784 | -$7,235 | -4.31 |


## L0247 · Scale-out, runner and break-even on the 2024 bot versions

*exit · NQ · n/a · closed: no edge · 2026-09*

*As reported, not re-verified: 11 trades*

![Exit features: a target ladder with the stop moved to break-even after the first target](../charts/L0247.svg)

**Idea.** Test the exit features of the 2024 bot against its template baselines: break-even at several trigger levels, a runner add-on, scale-in, and one-, two- and three-leg target ladders.

**Test.** 19 arms on long and short settings over 7 segments (266 jobs), paired by entry, 32 comparisons with a bootstrap bar.

**Result.** 32 of 32 inconclusive. The long runner add-on is positive in all 8 cells ($111 against $79 a contract on holdout) but no interval clears zero; break-even at 0.9 changes 3 to 11 trades a cell. The bot version matters more than the exit: $79, $22 and $5 a contract on holdout longs for three versions.

**Verdict.** No exit feature is shown to help.

## L0248 · Exit by swapping into the next strategy's signal

*exit · NQ · n/a · closed: no edge · 2026-10 · replay engine*

*As reported, not re-verified: 5,920 trades*

![Swap exit: close an open trade as soon as a different strategy fires, and take the new trade](../charts/L0248.svg)

**Idea.** When another strategy fires, close the open trade from a different strategy and take the new one.

**Test.** 10 passing NQ trade lists 2023-01 to 2026-09 (5,920 trades), week-shifted nulls; a wider search with 159 replay-engine trade lists as exit triggers (1,525 cells) and 1,013 subsets.

**Result.** 3 of 49 pair cells pass against a null median of 3. One slot: hold-first +$82k and +$139k a year by period against always-swap +$62k and +$72k. Out of sample the picked triggers lose $191k against the strategies' own exits.

**Verdict.** No strategy firing tells you to drop another's open trade; own exits beat every swap rule.

## L0249 · Trailing 'rider' exit against a fixed target

*exit · NQ; MNQ · 1-second · closed: no edge · 2026-10*

![Trailing exit: after a set gain, a stop follows the best price in place of a fixed target](../charts/L0249.svg)

**Idea.** Replace the fixed target with a trail a fraction of ATR behind the best price, armed after a set gain.

**Test.** 100-cell grid on 930 NQ days of 1-second bars over squeeze entries, random entries and a set of the author's manual fills.

**Result.** No cell beats the fixed bracket on any entry set; the default setting costs about $0.20 per MNQ.

**Verdict.** Keep the target.

## L0250 · Wide stop with a reversal-bar cut on scalps

*exit · NQ · 1-min · closed: no edge · 2026-10*

![Mechanical cut: hold a scalp with a wide stop and exit on two closes under the average](../charts/L0250.svg)

**Idea.** Use a wide stop and cut the trade when a 1-minute reversal bar or two closes under the 1-minute volume-weighted average appear.

**Test.** Discretionary entries, 30,000 wick entries and random entries.

**Result.** Mechanical cuts fire on about half the trades and cost $1 to $4 a trade everywhere.

**Verdict.** Management moves the win rate, not the expectancy.

## L0251 · 'Initial move used up' and near-miss stop rules

*exit · NQ; MES; M2K · 1-min · closed: no edge · 2026-11*

![Near-miss stop rule: after a fade gets most of the way to target, move the stop to the entry](../charts/L0251.svg)

**Idea.** Skip a fade if the first bounce has already happened, or wait for a bounce and a half pullback; and once a trade has gone 50, 75 or 90 % of the way to target, move the stop to the entry or to half, or take profit there.

**Test.** 8,991 NQ candle-turn entries 2025-26, confirmed on 34,416 from 2019-2024, MES and M2K.

**Result.** Entering after a bounce was not worse (+$1.09 gap, inside its margin; slightly better on 2019-2024). Pullback entries made -$1.36 to -$1.78. A trade back at its entry after nearly reaching target still hit the target at the unconditional rate (71 % and 65 %). Stop and take-profit rules moved results by -$0.33 to +$0.13 with opposite signs across periods.

**Verdict.** The move is not used up, and a trade back at its entry is a fresh trade: no rule.

## L0252 · ATR-scaled time cuts on mechanical fade and join lines

*exit · NQ · Seconds to minutes · closed: no edge · 2026-11*

![Time cut: close a scalp that has not reached its target within a volatility-scaled time](../charts/L0252.svg)

**Idea.** Cut a scalp that has not finished within a volatility-scaled time (a unit of 60 seconds times the squared ratio of target to ATR), either always or only when it is red.

**Test.** 450,000 stored mechanical entries on 15 fade and join lines, NQ ticks 2023-01 to 2026-11, three stops by nine time rules = 405 line-variants.

**Result.** 0 of 405 were net positive overall or in both halves; every cell lost $1.2 to $3.1 a micro trade and a time cut moved a line by 30 cents at most.

**Verdict.** Exits cannot fix the mechanical entries.

## L0253 · Bracket grid for a volume-pace fade rule

*exit · MNQ; MES · 1-min · closed: costs eat the edge · 2026-11*

![Fade bracket: a short with a target below and a stop above, each tried from 0.5 to 2 ATR away](../charts/L0253.svg)

**Idea.** Search the target (0.5 to 2 ATR, capped or not) and stop (0.5 to 2 ATR) for a volume-pace fade rule.

**Test.** 45 configurations fully re-run on 50 days of MNQ ticks and 53 days of MES ticks.

**Result.** All negative: best MNQ -$1.26 a contract, best MES -$1.06, and the best cells differ by market. Gross is about -$0.2 to -$0.5, so commission is the gap.

**Verdict.** No bracket makes it positive.

## L0254 · Exit a fade after a big candle against it

*exit · NQ; MES; M2K · 1-min · closed: no edge · 2026-11*

![Fade exit: leave a short fade when a big 1-minute candle closes against it](../charts/L0254.svg)

**Idea.** If a 1-minute candle closes against the fade with a body of 0.5 to 1.0 ATR, exit at once, or look 15 to 60 seconds into the next candle and stay only if it turns back in the trade's favour.

**Test.** 8,991 fixed NQ entries 2025-26, 21 rules, confirmed on NQ 2019-2024, MES and M2K; drawdown checked separately.

**Result.** 0 of 21: the gain per trade ran from -$0.43 to +$0.09. At the decision moment holding beat exiting by about $1 to $2, and 17 to 34 % of exited trades were going to hit the target. Exiting at once lowered the average loser but deepened the running drawdown.

**Verdict.** By the time the candle closes most of the loss is taken; exiting only adds slippage.

## L0255 · Exit grid on fixed fade entries (targets, trail, limit)

*exit · NQ; MNQ · 1-min · closed: no edge · 2026-11*

![Exit test on a fade: the entry is kept and the target is moved to the 1-minute average](../charts/L0255.svg)

**Idea.** Keep the entries of a volume-pace fade rule and change the exit: target at the 1-minute average, scale out then run to the average, a 0.5 ATR trail, wider targets, tighter stops, or a limit entry one to two ticks better.

**Test.** 45,687 replicated entries of the rule from 2025-01 to 2026-09 re-simulated on ticks, pre-stated.

**Result.** No exit was positive: baseline -$2.13 a contract, average-at-entry target -$1.98, tighter stops -$2.17 to -$2.22. The limit entry filled 64 to 78 % and kept the losers; the trades it missed made +$0.84 at market.

**Verdict.** Exits do not rescue the entries.

## L0256 · Exit if the next 5-second block is not with the trade

*exit · NQ; MES; M2K; MNQ · 5-second pace blocks · closed: no edge · 2026-11*

![Follow-through exit: close a fade if the next 5-second block does not go its way](../charts/L0256.svg)

**Idea.** After a fade fills, exit at the close of the next 5-second block of trading unless the trade's side is leading in it (six rule variants).

**Test.** Mechanical candle-turn entries on NQ 2025-26 (9,005) and 2019-2024 (34,356), MES and M2K, with cut-everything and mirror controls; the author's own fades read separately.

**Result.** Mechanical: -$0.65 a micro contract on NQ 2025-26 (both years negative) and -$0.15 to -$0.46 on 2019-2024 for all six rules. Trades without a block in their favour are worse, but the loss is already in the price and holding recovers about 0.9 point. On the author's own fades the rule leaned positive without meeting the pass bar.

**Verdict.** Fails mechanically everywhere; a lead on the author's own trades only.

## L0257 · Fade exits: fast candle-against exit and average-line target

*exit · MNQ; NQ · 1-min, up to 30 minutes · closed: costs eat the edge · 2026-11*

*As reported, not re-verified: 22 % wins*

![Fade exit: hold a fade until price gets back to the 1-minute volume-weighted average line](../charts/L0257.svg)

**Idea.** Improve mechanical or model-picked fades with exits: leave fast when the entry candle turns against, take a small scalp and run the rest, or target the 1-minute volume-weighted average line itself with an early exit if 0.15 ATR against in the first 60 seconds.

**Test.** 9,210 random fade moments over 442 days across 165 cells, then a pre-stated holdout on 15,286 moments from 2018-12 to 2024-12.

**Result.** Model picks were worse than all moments under every exit and 0 of 77 fast-exit cells were positive. The only non-negative family was the average-line target; on the holdout it made +$0.48 plus or minus 0.19 per MNQ with 22% winners, positive in 4 of 6 year groups, which fails the year bar. Scalping first always hurt.

**Verdict.** Closed as pre-stated: the remaining +$0.4 to $0.5 a trade equals one extra tick of slippage on the trades that exit early.

## L0258 · Scale-in on pace for a mechanical fade rule

*sizing · NQ; MES; M2K · Seconds · closed: no edge · 2026-11*

**Idea.** On a mechanical fade rule, add a micro contract when open profit reaches 25, 50 or 75 % of the target within 10 to 60 seconds, on matching pace seconds, on a pullback limit at the entry, or combinations, up to three contracts.

**Test.** NQ ticks 2025-01 to 2026-09 and 2019-2024, MES and M2K, pre-stated bar; then the plans on 2,237 model-gated bot trades over 400 sessions.

**Result.** 0 of 36 plain cells, 0 of 14 other triggers, 0 of 4 limit-at-entry and 0 of 3 combinations. The add at 50 % within 30 seconds made -$1.11 a micro (4,131) and -$1.41 on 2019-2024 (13,317). On the model-gated bot no plan was profitable: one micro -$0.80, two from the start -$1.60.

**Verdict.** The trigger carries no information; scaling only loses less by carrying less size.

## L0259 · Scale-in plans on the fade bots' rule

*sizing · MNQ · 1-min bands, ticks · closed: no edge · 2026-11*

*As reported, not re-verified: 5,006 trades*

**Idea.** Start with one contract and add at half way to the target, on volume pace, or by limit at the entry price, with a regular-hours and ATR filter, with and without the fade model gate.

**Test.** Fade-bot trades on MNQ ticks 2025-01 to 2026-11-27 (5,006 trades without the model, 1,475 with), pre-stated bar, 38 cells.

**Result.** 0 of 8 adds pay and 0 of 11 plans help or are profitable. One contract -$0.54 +-0.60 per MNQ without the model, -$0.34 +-1.10 with; the half-way add +$0.80 +-0.73; the build then in use -$0.56.

**Verdict.** Adds are about zero on a rule with no edge; scale-in is not a fix for the bots.

## L0260 · Stop-and-reverse once after a stop-out

*exit · NQ; ES · n/a · closed: no edge · 2026-11 · bar or data study*

![Stop and reverse: when a trade is stopped out, take one trade the other way](../charts/L0260.svg)

**Idea.** When a trade is stopped out, immediately take one trade the other way.

**Test.** Pre-registered bar study.

**Result.** Fails (no figures recorded).

**Verdict.** Closed.

## L0261 · Volume pace as an exit

*exit · NQ; MNQ · 5- to 60-second windows · closed: no edge · 2026-11*

![Pace exit: hold a fade while volume pace is good, leave when the pace drops](../charts/L0261.svg)

**Idea.** Stay in a fade while volume pace stays good in its direction and exit when it drops; 38 variants including pace falling from its peak, the other side's pace, volume dry-up and climax take-profits.

**Test.** 9,210 mechanical fade moments on 442 days, 1 MNQ after costs, with plain clock exits as the control.

**Result.** The plain bracket makes -$0.68 a trade (plus or minus 0.45); no pace exit gets above zero (best -$0.11) and none beats a plain 120-second clock exit (-$0.40). Good pace at entry is worse mechanically: -$2.05 on 1,556 moments.

**Verdict.** Pace exits do not help.

## L0262 · Volume-pace logic as an exit on other strategies

*exit · MNQ; NQ · Seconds to minutes · closed: no edge · 2026-11*

*As reported, not re-verified: 35 % wins*

![Pace exit: leave a trade when the volume pace on its own side is spent](../charts/L0262.svg)

**Idea.** Exit trades from five other entry lists and from a volume-pace fade rule when the volume pace on the trade's own side is spent, when the other side re-engages, or when an opposite fade setup appears.

**Test.** 146,531 fixed entries re-simulated on ticks, selected on 2021-22 and tested 2023 to 2026-08.

**Result.** 0 of 18 beat the strategy's own exit; every pace exit was worse in the test period (-$1.70 to -$2.67 a micro against -$1.06 to -$2.08). Pace exits cut winners, holding 6 to 37 seconds with 25 to 35 % wins.

**Verdict.** Pace is not a useful exit signal.
