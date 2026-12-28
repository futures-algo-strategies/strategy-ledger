# Published and outside methods

34 rejected ideas. Columns and units are explained in the README.

## L0277 · %R pullback-reclaim alert (a published alert)

*entry · ES; NQ · 1-, 2- and 5-min · closed: no edge · 2026-09*

![Pullback reclaim: buy when a green bar closes back above the pullback's open](../charts/L0277.svg)

**Idea.** A published alert: after a 2- to 3-bar pullback, enter when a green bar reclaims the pullback's open by 0.03 percent, stop under the pullback low, with a ladder of percentage targets (shorts mirrored).

**Test.** Pre-registered test on ES and NQ 1-minute data 2021-08 to 2026-08 at three bar sizes, market and limit entries, costs included, with hour-matched random controls; then a 103-test regime sweep and a flow sweep.

**Result.** Every cell lost $16 to $54 a contract, 0 of 6 years, and random same-side entries beat the signal everywhere. A first pass showed +$43 a contract on NQ limits, which was a same-bar limit-fill artifact (-$20 with exits from the next bar). 0 of 48 regime candidates cleared the shuffle test.

**Verdict.** No edge as implemented here; no regime or flow filter rescues it.

## L0278 · Classic indicator entries: Bollinger, RSI, SuperTrend

*entry · NQ; ES; YM; RTY · 5-min and 15-min · closed: no edge · 2026-09*

![Bollinger band re-entry, one of the textbook entries tested: buy when price closes back inside the lower band](../charts/L0278.svg)

**Idea.** Textbook entries from an external list: Bollinger band re-entry and excursion, RSI recovery from oversold, the 2-period RSI with a trend filter, and a SuperTrend flip, all with a 1.0 ATR stop and 1.3 ATR target.

**Test.** 48 cells on NQ and ES against market-entry placebos, with YM and RTY replication of any pass.

**Result.** 0 cells cleared. Bollinger was below placebo on NQ and at placebo on ES; the only positive cell, 2-period RSI with a 50-bar average on NQ 15-minute longs (+$14.17 a contract), failed on years and did not replicate on YM and RTY; SuperTrend NQ 15-minute long lost $9.47.

**Verdict.** No edge in any of them, as implemented here.

## L0279 · Classic indicator entries: Stochastic, MACD, VIDYA, TII

*entry · NQ; ES; YM; RTY · 5-min and 15-min · closed: did not hold out of sample · 2026-09*

![One of the textbook entries: buy when the stochastic climbs back out of its oversold zone](../charts/L0279.svg)

**Idea.** More textbook entries: four stochastic forms (oversold exit, K/D zone, mid trend, pop), MACD signal and zero crosses, a VIDYA adaptive-average flip against a 20-bar EMA cross benchmark, and a Trend Intensity Index cross.

**Test.** 72 cells on NQ and ES against market-entry placebos, then a 42-window YM and RTY replication of the one pass.

**Result.** 71 cells failed. The one that cleared, a stochastic oversold exit on NQ 15-minute longs (+$22.11 a contract, n 3,455, 5 of 6 years), was below placebo on every YM and RTY cell. The whole external indicator list was 120 cells with 0 survivors.

**Verdict.** No edge, as implemented here; an NQ 15-minute long that beats placebo by 1 to 3 ticks is this harness's false-positive signature.

## L0280 · Kaabar candlestick-pattern screen

*entry · NQ · 5-min, 15-min · closed: no edge · 2026-09 · bar or data study*

![Candlestick-pattern entry: buy at the open of the bar after a pattern completes, with a fixed bracket](../charts/L0280.svg)

**Idea.** About 30 parameter-free open-high-low-close patterns from Kaabar's pattern-recognition book (Slingshot, Bottle, Tower, Euphoria, Hikkake, Tasuki, Star, On Neck and others), entered at the next bar's open, as implemented here.

**Test.** 30 patterns by 2 sides by 2 timeframes, 120 cells on five years of NQ (2021-08 to 2026-08), bracket of 1.3 average true ranges target and 1.0 stop with a 20-bar cap, costs $3.98 plus a tick a side, count-matched random control.

**Result.** Nothing reached t 1.5; the best cell was Tower short on 5-minute bars at +$27.58 a contract over 1,704 trades, t +1.42, where chance alone should give a maximum near t 3. Every cell with a real sample was negative or flat (Engulfing -$8.99 over 1,965 trades; Euphoria -$24.12).

**Verdict.** No candidates as implemented here; the planned larger batch of replay runs was cancelled. A later review notes the screen had saved-artifact and transformation issues, so it does not prove every pattern and indicator combination is without edge.

## L0281 · Range-day fade of new session highs and lows (a price-action course manual)

*entry · NQ; ES · 1-min · closed: no edge · 2026-09 · bar or data study*

![Range-day fade: sell a new session high while the day is still inside the overnight range](../charts/L0281.svg)

**Idea.** On days still inside the overnight range, fade every new regular-session high or low, as implemented here.

**Test.** NQ and ES 1-minute bars 2021-08 to 2026-08, against an hour-matched random bar.

**Result.** NQ +$72 an event at 30 minutes pooled but day-level t 1.1, and the first-event version is negative (day t -2.7); ES about zero. Fading outside the overnight range loses $169 an event to the close.

**Verdict.** No edge as implemented here; do not re-run.

## L0282 · Reversal of the first move at the open (a price-action course manual)

*entry · NQ; ES · 1-min · closed: no edge · 2026-09 · bar or data study*

![Opening reversal: sell the first move up after the open, expecting it to reverse within five minutes](../charts/L0282.svg)

**Idea.** Fade the first move after the open, expecting it to reverse within five minutes.

**Test.** NQ and ES 1-minute bars 2021-08 to 2026-08.

**Result.** The reversal rate is 44 to 51 % and the fade earns about zero or less.

**Verdict.** A coin flip as implemented here.

## L0283 · Second-entry pullbacks at the 21 EMA (a price-action course manual)

*entry · NQ; ES; YM; RTY · 2-min and 5-min · closed: no edge · 2026-09 · replay engine*

*As reported, not re-verified: 194,712 trades*

![Second entry: buy the second attempt of a pullback to resume the trend at the 21-bar average](../charts/L0283.svg)

**Idea.** Enter with the trend on the second attempt of a pullback to resume (the second entry), with the book's extras: stop-order entry, trend-bar majority, EMA slope, outside the overnight range, quarter-ATR scalp or 2:1 targets.

**Test.** Replay-engine campaigns over 122 windows and 4 symbols: 194,712 trades for the engine's existing second-entry mode, 39,934 for the book-exact variants; all predictions pre-registered.

**Result.** 0 of 32 cells pass for the existing mode and 0 of 40 for the book-exact rules. The quarter-ATR scalp wins 76 % of the time and loses $8.9 a contract. Residue: NQ 5-minute regular-hours second-entry longs +$41.49 a contract, 8 of 9 years, n 448, but against a random-long placebo the paired t is 1.61.

**Verdict.** The manual is closed; the book's rules, as implemented here, make the second entry worse, and the one long slice is logged, not taken further.

**Replay runs.** Every replay-engine run tied to this idea, computed for this edition: one contract a trade, after $3.98 a round trip, whole trade list. "Windows" is the number of contract periods in the list. See the README for the definitions. The viewer (`index.html`) shows a board and an equity curve for each row.

| Run | Market | Windows | Trades | Wins | Net P&L | $ a trade | Profit factor | Sharpe | Max drawdown | Avg win | Avg loss | Largest win | Largest loss | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every second entry by leg count, 09:35-15:30, 2-minute bars | NQ | 31 | 5,148 | 30 % | -$52,774 | -$10 | 0.91 | -0.78 | -$81,258 | +$371 | -$171 | +$3,266 | -$3,864 | -2.23 |
| Every second entry by leg count, 09:35-15:30, 2-minute bars | ES | 31 | 4,623 | 34 % | -$26,300 | -$6 | 0.92 | -0.69 | -$30,383 | +$204 | -$111 | +$2,709 | -$1,191 | -1.99 |
| Every second entry by leg count, 09:35-15:30, 2-minute bars | YM | 30 | 4,926 | 32 % | -$23,805 | -$5 | 0.91 | -0.93 | -$25,440 | +$146 | -$76 | +$1,556 | -$1,294 | -2.61 |
| Every second entry by leg count, 09:35-15:30, 2-minute bars | RTY | 30 | 4,616 | 30 % | -$46,447 | -$10 | 0.79 | -2.23 | -$46,912 | +$127 | -$70 | +$556 | -$524 | -6.22 |
| Every second entry by leg count, 09:35-15:30, 5-minute bars | NQ | 31 | 2,024 | 33 % | +$47,214 | +$23 | 1.14 | 0.81 | -$9,399 | +$564 | -$245 | +$4,286 | -$1,994 | +2.30 |
| Every second entry by leg count, 09:35-15:30, 5-minute bars | ES | 31 | 1,862 | 33 % | -$6,748 | -$4 | 0.96 | -0.21 | -$13,970 | +$301 | -$152 | +$1,509 | -$1,191 | -0.60 |
| Every second entry by leg count, 09:35-15:30, 5-minute bars | YM | 30 | 1,858 | 31 % | -$18,390 | -$10 | 0.87 | -0.83 | -$19,960 | +$212 | -$110 | +$931 | -$1,089 | -2.32 |
| Every second entry by leg count, 09:35-15:30, 5-minute bars | RTY | 30 | 1,853 | 32 % | -$2,835 | -$2 | 0.98 | -0.14 | -$7,030 | +$203 | -$99 | +$861 | -$684 | -0.39 |
| Every second entry by leg count, all sessions, 2-minute bars | NQ | 31 | 19,234 | 31 % | -$153,731 | -$8 | 0.89 | -1.75 | -$174,130 | +$218 | -$110 | +$3,266 | -$3,864 | -4.98 |
| Every second entry by leg count, all sessions, 2-minute bars | ES | 31 | 16,037 | 35 % | -$106,027 | -$7 | 0.87 | -2.18 | -$110,901 | +$130 | -$79 | +$2,709 | -$1,191 | -6.26 |
| Every second entry by leg count, all sessions, 2-minute bars | YM | 30 | 17,054 | 33 % | -$119,335 | -$7 | 0.81 | -3.48 | -$121,145 | +$89 | -$54 | +$1,556 | -$1,294 | -9.83 |
| Every second entry by leg count, all sessions, 2-minute bars | RTY | 30 | 14,886 | 32 % | -$152,831 | -$10 | 0.70 | -5.85 | -$153,369 | +$77 | -$51 | +$556 | -$524 | -16.38 |
| Every second entry by leg count, all sessions, 5-minute bars | NQ | 31 | 7,825 | 32 % | -$15,659 | -$2 | 0.98 | -0.19 | -$33,032 | +$335 | -$161 | +$4,286 | -$1,994 | -0.53 |
| Every second entry by leg count, all sessions, 5-minute bars | ES | 31 | 7,167 | 33 % | -$38,000 | -$5 | 0.92 | -0.83 | -$44,196 | +$194 | -$105 | +$1,859 | -$1,191 | -2.37 |
| Every second entry by leg count, all sessions, 5-minute bars | YM | 30 | 7,245 | 32 % | -$64,015 | -$9 | 0.83 | -2.10 | -$68,241 | +$132 | -$75 | +$1,221 | -$1,089 | -5.90 |
| Every second entry by leg count, all sessions, 5-minute bars | RTY | 30 | 7,012 | 32 % | -$60,498 | -$9 | 0.81 | -2.26 | -$61,509 | +$117 | -$68 | +$861 | -$1,029 | -6.27 |
| Second entry with trend-bar majority and EMA slope, 2-minute bars | NQ | 31 | 1,380 | 38 % | -$26,202 | -$19 | 0.88 | -0.62 | -$37,229 | +$358 | -$246 | +$1,556 | -$3,864 | -1.76 |
| Second entry with trend-bar majority and EMA slope, 2-minute bars | ES | 31 | 1,294 | 43 % | -$3,713 | -$3 | 0.97 | -0.17 | -$10,909 | +$199 | -$155 | +$1,009 | -$1,191 | -0.48 |
| Second entry with trend-bar majority and EMA slope, 2-minute bars | YM | 30 | 1,421 | 40 % | -$6,816 | -$5 | 0.92 | -0.43 | -$8,777 | +$142 | -$103 | +$761 | -$809 | -1.19 |
| Second entry with trend-bar majority and EMA slope, 2-minute bars | RTY | 30 | 1,403 | 38 % | -$16,884 | -$12 | 0.80 | -1.32 | -$18,884 | +$123 | -$95 | +$556 | -$524 | -3.67 |
| Second entry with trend-bar majority and EMA slope, 5-minute bars | NQ | 31 | 670 | 39 % | -$4,147 | -$6 | 0.97 | -0.10 | -$15,053 | +$551 | -$362 | +$2,046 | -$1,829 | -0.29 |
| Second entry with trend-bar majority and EMA slope, 5-minute bars | ES | 31 | 640 | 39 % | -$7,897 | -$12 | 0.90 | -0.39 | -$10,064 | +$294 | -$205 | +$1,134 | -$1,191 | -1.10 |
| Second entry with trend-bar majority and EMA slope, 5-minute bars | YM | 30 | 628 | 41 % | -$2,679 | -$4 | 0.95 | -0.18 | -$8,757 | +$208 | -$152 | +$931 | -$1,089 | -0.51 |
| Second entry with trend-bar majority and EMA slope, 5-minute bars | RTY | 30 | 606 | 40 % | -$52 | $0 | 1.00 | -0.00 | -$4,417 | +$203 | -$138 | +$696 | -$684 | -0.01 |
| Stop-order entry with quarter-ATR scalp target, 2-minute bars | NQ | 31 | 1,888 | 77 % | -$21,044 | -$11 | 0.82 | -0.97 | -$21,639 | +$67 | -$274 | +$931 | -$2,019 | -2.75 |
| Stop-order entry with quarter-ATR scalp target, 2-minute bars | ES | 31 | 1,917 | 79 % | -$18,342 | -$10 | 0.75 | -1.32 | -$18,593 | +$36 | -$176 | +$234 | -$1,291 | -3.76 |
| Stop-order entry with quarter-ATR scalp target, 2-minute bars | YM | 30 | 1,936 | 78 % | -$13,345 | -$7 | 0.73 | -1.60 | -$13,373 | +$24 | -$114 | +$161 | -$834 | -4.48 |
| Stop-order entry with quarter-ATR scalp target, 2-minute bars | RTY | 30 | 1,879 | 77 % | -$16,363 | -$9 | 0.65 | -2.11 | -$16,636 | +$21 | -$109 | +$101 | -$479 | -5.92 |
| Stop-order entry with quarter-ATR scalp target, 5-minute bars | NQ | 31 | 903 | 76 % | -$8,084 | -$9 | 0.90 | -0.37 | -$11,238 | +$108 | -$376 | +$616 | -$1,869 | -1.07 |
| Stop-order entry with quarter-ATR scalp target, 5-minute bars | ES | 31 | 870 | 74 % | -$11,900 | -$14 | 0.76 | -0.95 | -$14,519 | +$60 | -$222 | +$409 | -$1,054 | -2.72 |
| Stop-order entry with quarter-ATR scalp target, 5-minute bars | YM | 30 | 842 | 76 % | -$7,431 | -$9 | 0.77 | -0.92 | -$8,229 | +$39 | -$162 | +$266 | -$729 | -2.57 |
| Stop-order entry with quarter-ATR scalp target, 5-minute bars | RTY | 30 | 812 | 75 % | -$7,142 | -$9 | 0.76 | -1.01 | -$8,762 | +$37 | -$147 | +$181 | -$394 | -2.81 |
| Stop-order entry, half-ATR target, capped signal bar, 2-minute bars | NQ | 31 | 1,073 | 62 % | -$4,896 | -$5 | 0.95 | -0.23 | -$10,046 | +$135 | -$231 | +$571 | -$2,019 | -0.66 |
| Stop-order entry, half-ATR target, capped signal bar, 2-minute bars | ES | 31 | 957 | 63 % | -$9,371 | -$10 | 0.82 | -0.80 | -$12,617 | +$72 | -$148 | +$359 | -$1,291 | -2.29 |
| Stop-order entry, half-ATR target, capped signal bar, 2-minute bars | YM | 30 | 1,093 | 62 % | -$6,080 | -$6 | 0.85 | -0.79 | -$6,214 | +$50 | -$98 | +$266 | -$834 | -2.18 |
| Stop-order entry, half-ATR target, capped signal bar, 2-minute bars | RTY | 30 | 1,033 | 63 % | -$4,181 | -$4 | 0.88 | -0.66 | -$4,357 | +$46 | -$90 | +$166 | -$429 | -1.84 |
| Stop-order entry, half-ATR target, capped signal bar, 5-minute bars | NQ | 31 | 503 | 60 % | -$1,552 | -$3 | 0.98 | -0.08 | -$7,416 | +$211 | -$319 | +$1,236 | -$1,244 | -0.22 |
| Stop-order entry, half-ATR target, capped signal bar, 5-minute bars | ES | 31 | 428 | 57 % | -$4,628 | -$11 | 0.87 | -0.46 | -$9,557 | +$122 | -$189 | +$821 | -$1,004 | -1.30 |
| Stop-order entry, half-ATR target, capped signal bar, 5-minute bars | YM | 30 | 507 | 62 % | -$2,558 | -$5 | 0.90 | -0.34 | -$3,800 | +$76 | -$137 | +$546 | -$729 | -0.93 |
| Stop-order entry, half-ATR target, capped signal bar, 5-minute bars | RTY | 30 | 492 | 54 % | -$8,278 | -$17 | 0.71 | -1.23 | -$9,537 | +$74 | -$125 | +$266 | -$394 | -3.43 |
| Stop-order entry, signal bar beyond overnight range, 2-minute bars | NQ | 31 | 750 | 42 % | -$4,310 | -$6 | 0.96 | -0.13 | -$16,782 | +$360 | -$268 | +$1,421 | -$4,224 | -0.37 |
| Stop-order entry, signal bar beyond overnight range, 2-minute bars | ES | 31 | 627 | 48 % | -$458 | -$1 | 0.99 | -0.03 | -$5,461 | +$194 | -$179 | +$934 | -$1,279 | -0.08 |
| Stop-order entry, signal bar beyond overnight range, 2-minute bars | YM | 30 | 715 | 47 % | +$4,204 | +$6 | 1.09 | 0.36 | -$3,468 | +$147 | -$117 | +$651 | -$969 | +1.01 |
| Stop-order entry, signal bar beyond overnight range, 2-minute bars | RTY | 30 | 780 | 46 % | -$3,384 | -$4 | 0.93 | -0.34 | -$5,501 | +$124 | -$113 | +$471 | -$569 | -0.93 |
| Stop-order entry, signal bar beyond overnight range, 5-minute bars | NQ | 31 | 303 | 44 % | +$2,889 | +$10 | 1.04 | 0.11 | -$10,199 | +$527 | -$396 | +$2,941 | -$1,889 | +0.30 |
| Stop-order entry, signal bar beyond overnight range, 5-minute bars | ES | 31 | 262 | 45 % | +$2,657 | +$10 | 1.08 | 0.19 | -$6,081 | +$302 | -$233 | +$1,259 | -$1,054 | +0.54 |
| Stop-order entry, signal bar beyond overnight range, 5-minute bars | YM | 30 | 269 | 46 % | +$579 | +$2 | 1.02 | 0.06 | -$3,478 | +$207 | -$171 | +$616 | -$499 | +0.16 |
| Stop-order entry, signal bar beyond overnight range, 5-minute bars | RTY | 30 | 295 | 42 % | -$3,724 | -$13 | 0.86 | -0.40 | -$4,872 | +$189 | -$159 | +$611 | -$739 | -1.12 |
| Strict second entry, 09:35-15:30 only, 2-minute bars | NQ | 31 | 3,104 | 36 % | -$47,184 | -$15 | 0.90 | -0.79 | -$73,787 | +$363 | -$232 | +$1,836 | -$3,864 | -2.25 |
| Strict second entry, 09:35-15:30 only, 2-minute bars | ES | 31 | 2,987 | 40 % | -$21,776 | -$7 | 0.92 | -0.69 | -$25,095 | +$199 | -$143 | +$2,709 | -$1,191 | -1.96 |
| Strict second entry, 09:35-15:30 only, 2-minute bars | YM | 30 | 3,087 | 38 % | -$25,866 | -$8 | 0.86 | -1.11 | -$28,846 | +$140 | -$100 | +$1,091 | -$1,294 | -3.10 |
| Strict second entry, 09:35-15:30 only, 2-minute bars | RTY | 30 | 2,937 | 38 % | -$28,029 | -$10 | 0.83 | -1.51 | -$29,434 | +$123 | -$92 | +$556 | -$524 | -4.22 |
| Strict second entry, 09:35-15:30 only, 5-minute bars | NQ | 31 | 1,155 | 40 % | +$9,153 | +$8 | 1.04 | 0.18 | -$22,740 | +$542 | -$348 | +$2,401 | -$1,994 | +0.53 |
| Strict second entry, 09:35-15:30 only, 5-minute bars | ES | 31 | 1,155 | 39 % | +$1,578 | +$1 | 1.01 | 0.06 | -$9,159 | +$303 | -$192 | +$1,509 | -$1,191 | +0.16 |
| Strict second entry, 09:35-15:30 only, 5-minute bars | YM | 30 | 1,129 | 38 % | -$8,788 | -$8 | 0.91 | -0.47 | -$11,661 | +$207 | -$141 | +$931 | -$1,089 | -1.32 |
| Strict second entry, 09:35-15:30 only, 5-minute bars | RTY | 30 | 1,123 | 39 % | -$3,315 | -$3 | 0.96 | -0.19 | -$7,435 | +$200 | -$135 | +$861 | -$794 | -0.52 |
| Strict second entry, all sessions, 2-minute bars | NQ | 31 | 11,448 | 37 % | -$122,143 | -$11 | 0.88 | -1.61 | -$153,499 | +$210 | -$141 | +$1,836 | -$3,864 | -4.59 |
| Strict second entry, all sessions, 2-minute bars | ES | 31 | 10,813 | 40 % | -$74,836 | -$7 | 0.88 | -1.84 | -$76,870 | +$124 | -$94 | +$2,709 | -$1,191 | -5.27 |
| Strict second entry, all sessions, 2-minute bars | YM | 30 | 10,335 | 38 % | -$80,848 | -$8 | 0.81 | -2.76 | -$83,973 | +$87 | -$66 | +$1,091 | -$1,294 | -7.74 |
| Strict second entry, all sessions, 2-minute bars | RTY | 30 | 8,850 | 37 % | -$94,923 | -$11 | 0.73 | -4.22 | -$95,024 | +$76 | -$62 | +$556 | -$524 | -11.84 |
| Strict second entry, all sessions, 5-minute bars | NQ | 31 | 4,528 | 39 % | +$804 | $0 | 1.00 | 0.01 | -$31,660 | +$330 | -$211 | +$2,461 | -$1,994 | +0.03 |
| Strict second entry, all sessions, 5-minute bars | ES | 31 | 4,604 | 39 % | -$8,799 | -$2 | 0.97 | -0.23 | -$23,777 | +$187 | -$123 | +$1,509 | -$1,191 | -0.66 |
| Strict second entry, all sessions, 5-minute bars | YM | 30 | 4,425 | 38 % | -$34,152 | -$8 | 0.86 | -1.32 | -$36,551 | +$128 | -$91 | +$1,136 | -$1,089 | -3.72 |
| Strict second entry, all sessions, 5-minute bars | RTY | 30 | 4,141 | 39 % | -$34,481 | -$8 | 0.84 | -1.52 | -$36,530 | +$113 | -$86 | +$861 | -$909 | -4.23 |
| Trend filter plus stop-order entry, 2-minute bars | NQ | 31 | 1,846 | 42 % | -$15,132 | -$8 | 0.95 | -0.29 | -$35,575 | +$360 | -$280 | +$1,556 | -$4,224 | -0.83 |
| Trend filter plus stop-order entry, 2-minute bars | ES | 31 | 1,858 | 46 % | -$13,645 | -$7 | 0.93 | -0.47 | -$16,929 | +$198 | -$184 | +$1,009 | -$1,291 | -1.33 |
| Trend filter plus stop-order entry, 2-minute bars | YM | 30 | 1,883 | 46 % | -$1,954 | -$1 | 0.98 | -0.10 | -$7,663 | +$141 | -$121 | +$696 | -$969 | -0.28 |
| Trend filter plus stop-order entry, 2-minute bars | RTY | 30 | 1,819 | 44 % | -$13,385 | -$7 | 0.88 | -0.87 | -$15,928 | +$124 | -$112 | +$556 | -$569 | -2.41 |
| Trend filter plus stop-order entry, 5-minute bars | NQ | 31 | 876 | 43 % | -$2,046 | -$2 | 0.99 | -0.04 | -$23,297 | +$547 | -$413 | +$2,941 | -$1,889 | -0.12 |
| Trend filter plus stop-order entry, 5-minute bars | ES | 31 | 847 | 44 % | -$1,284 | -$2 | 0.99 | -0.05 | -$10,406 | +$307 | -$248 | +$1,784 | -$1,066 | -0.13 |
| Trend filter plus stop-order entry, 5-minute bars | YM | 30 | 827 | 44 % | -$2,501 | -$3 | 0.97 | -0.14 | -$9,653 | +$211 | -$172 | +$1,111 | -$1,154 | -0.39 |
| Trend filter plus stop-order entry, 5-minute bars | RTY | 30 | 786 | 44 % | -$1,273 | -$2 | 0.98 | -0.08 | -$4,660 | +$201 | -$159 | +$701 | -$739 | -0.22 |


## L0284 · VWMA Tension multi-timeframe: breakout and early reversal

*entry · NQ; ES · 1-min with 5 and 15-min averages · closed: no edge · 2026-09 · bar or data study*

![Compression breakout: buy when three volume-weighted averages snap from tangled to fully stacked](../charts/L0284.svg)

**Idea.** Two untested hypotheses from a TradingView indicator built on 1, 5 and 15-minute volume-weighted averages: enter when the three averages snap from mixed to fully stacked while their spread is still compressed, and trade against the slow trend when the fast average's slope turns.

**Test.** NQ and ES 1-minute bars 2018-10 to 2026-09, pre-registered, entries 09:35 to 15:30 Eastern, against 20 random-entry seeds from the same clock hour on another day.

**Result.** All four cells failed. Compression breakout: NQ -$29.78 a contract (2,552 trades), ES -$16.53 (2,591). Early reversal: NQ -$14.36 (18,954 trades), ES -$32.77 (19,154). Each was positive in at most 1 of 8 years.

**Verdict.** VWMA Tension, as implemented here, is closed; its other three hypotheses overlapped tests that had already failed or were marginal.

## L0285 · Crabel opening-range breakout after narrow-range days

*entry · NQ; ES · Day · closed: no edge · 2026-10*

![Breakout after a narrow day: buy when price moves the stretch away from the open](../charts/L0285.svg)

**Idea.** After a narrowest-range-of-four day or an inside day, enter when price moves the average 'stretch' away from the open.

**Test.** Pre-registered test with 20 controls.

**Result.** NQ makes +104, +160 and +436 across the three periods but t is 1.31 and it beats only 15 of 20 controls in 2023-24; ES is negative. The direction of the published claim holds on NQ: contraction days pay about three times ordinary days.

**Verdict.** Fails as a rule as implemented here; the contraction-day idea was kept as a filter lead and later failed too.

## L0286 · First half-hour predicts last half-hour (Gao et al.)

*entry · NQ; ES · 30-min · closed: no edge · 2026-10*

![Intraday momentum: trade the last half hour in the direction of the first half hour](../charts/L0286.svg)

**Idea.** Trade the last half hour of the session in the direction of the first half hour's move, the published intraday momentum effect.

**Test.** Pre-registered test on NQ and ES since 2018.

**Result.** Negative in 7 of 8 years; the correlation between the two half hours is negative since 2018 (-0.07 on NQ, -0.11 on ES).

**Verdict.** Fails on both markets as implemented here.

## L0287 · Fisher ACD opening range

*entry · NQ; ES · 15-min opening range · closed: no edge · 2026-10*

![Opening-range break: buy the close through the A-up level](../charts/L0287.svg)

**Idea.** Trade breaks of the A and C points set off the 15-minute opening range.

**Test.** Pre-registered test in US hours.

**Result.** Fails on NQ and ES: NQ t 0.9 with drawdowns of -$63k to -$70k across this and the school-run test.

**Verdict.** No edge in US index hours as implemented here; the crude version is untested.

## L0288 · Five-indicator momentum stack (a posted QQQ options model)

*entry · NQ; ES · 5-min · closed: no edge · 2026-10*

![Five-indicator momentum stack: buy at the first bar all five indicators agree, exit when the averages flip or after 60 minutes](../charts/L0288.svg)

**Idea.** A posted options model: buy calls or puts when five indicators agree (a momentum pressure reading, the volume flow indicator, TTM Squeeze, an EMA stack and a Laguerre trend); tested mechanically on the futures as entry at the first bar all five agree, exit on an EMA 8/21 change or 60 minutes.

**Test.** 5-minute regular-hours bars on NQ and ES, two periods (2023-24 and 2025-26), four cells, 20 random controls.

**Result.** NQ 0 of 4 cells: -$31 and -$70, -$21 and -$87, +$15 and -$32, -$8 and -$22 a trade; beats 3 to 14 of 20 random runs. ES is positive in 2023-24 (+$33 to +$58) and negative in 2025-26. The EMA stack alone is negative; the volume flow indicator alone is the one positive part (t 0.64).

**Verdict.** Fails as implemented here; no edge on the underlying, so the options version was not priced.

## L0289 · Hougaard school run

*entry · NQ; ES · 15-min · closed: no edge · 2026-10*

![School run: bracket the second 15-minute bar of the session and buy the break of its high](../charts/L0289.svg)

**Idea.** Bracket the second 15-minute bar of the session and trade the break of it.

**Test.** Pre-registered test in US hours.

**Result.** Fails on NQ and ES as implemented here: NQ t 0.6.

**Verdict.** No edge in US index hours; the DAX-open version is untested.

## L0290 · Larry Williams Oops gap reversal

*entry · NQ; ES · Day · closed: no edge · 2026-10*

![Oops reversal: the market opens below yesterday's low, then a buy when price trades back up to that low](../charts/L0290.svg)

**Idea.** Fade an opening gap beyond yesterday's range when price trades back to yesterday's extreme.

**Test.** Pre-registered test alongside the volatility breakout.

**Result.** Fails; the note gives no figures.

**Verdict.** No edge as implemented here.

## L0291 · Other ICT concepts tested mechanically

*entry · NQ; ES · 1- to 60-min · closed: no edge · 2026-10 · bar or data study*

![One of the concepts, the inverse gap: buy when price breaks back up through a gap left by a fast drop](../charts/L0291.svg)

**Idea.** Mechanical versions of published ICT ideas: inverse gap (join the break through the gap), optimal trade entry at a 70.5 percent retrace, Judas swing, turtle soup, silver bullet windows, the 2022 model, breaker, unicorn, equal-highs sweep, Asia and London range sweeps, opening-gap edges and timed macros.

**Test.** Bar study on NQ and ES 2018 to 2026 with the corrected resting-limit simulator.

**Result.** All fail as implemented here. The inverse gap lost $56 and $96 a trade; the 2022 model and the morning silver bullet were misses before the simulator fix and failures after it.

**Verdict.** None of the concepts holds up as a rule, as implemented here.

## L0292 · Raschke 80-20 reversal

*entry · NQ; ES · Daily · closed: no edge · 2026-10*

![80-20 reversal: after a day that opens near its high and closes near its low, buy a break of that low the next morning](../charts/L0292.svg)

**Idea.** After a day that opens near one end of its range and closes near the other, fade a break of that day's extreme the next morning.

**Test.** Pre-registered test on NQ and ES.

**Result.** Fails as implemented here, and it is too rare on NQ at about 12 setups a year.

**Verdict.** No edge as implemented here.

## L0293 · Raschke Anti (3-10 oscillator hook)

*entry · NQ; ES · n/a · closed: no edge · 2026-10*

![Oscillator hook: buy when the 3-10 oscillator turns back up in the direction of its slower line](../charts/L0293.svg)

**Idea.** Enter on a hook of the 3-10 oscillator back in the direction of its slower line.

**Test.** Pre-registered test on NQ and ES with neighbouring settings.

**Result.** Fails on both markets as implemented here; no neighbouring setting is positive in both halves.

**Verdict.** No edge.

## L0294 · Raschke Holy Grail pullback

*entry · NQ; ES · 15-min · closed: no edge · 2026-10*

![Trend pullback: buy the first touch of the 20-bar average in a strong trend](../charts/L0294.svg)

**Idea.** When ADX is above 30, buy or sell the first pullback to the 20-bar EMA.

**Test.** Pre-registered test on NQ and ES with neighbouring settings.

**Result.** As implemented here it fails on both markets; no neighbouring setting is positive in both halves.

**Verdict.** No edge.

## L0295 · Volume Price Analysis daily bars

*entry · NQ; ES · Daily · closed: no edge · 2026-10 · bar or data study*

![Selling climax: buy after a wide down day on heavy volume and hold the next day](../charts/L0295.svg)

**Idea.** Next-day trades from the signature bars of Volume Price Analysis and Wyckoff: selling climax, topping volume, no demand, stopping volume, upthrust and similar.

**Test.** About 1,580 daily sessions per market 2018-26 with 20 date-shifted controls.

**Result.** Selling climax then long makes +$1,700 a contract next day on NQ in 2023-26 but -$108 in 2018-22 and beats only 9 of 20 controls. Topping volume, no demand and fading big-volume days all fail; most other signature bars occur 8 times or fewer in eight years.

**Verdict.** No next-day bias as implemented here; the book's bars barely exist on index futures.

## L0296 · 13 / 50 RMA crossover on twice the chart timeframe

*entry · NQ · 1, 2 and 10-min · closed: costs eat the edge · 2026-11 · bar or data study*

*As reported, not re-verified: 4,281 trades*

![Average crossover: buy when the 13-period Wilder average crosses above the 50, reverse on the cross back](../charts/L0296.svg)

**Idea.** Trade the cross of the 13 and 50 Wilder averages computed on a timeframe twice the chart's, reversing on the opposite cross, flat at 15:55.

**Test.** Pre-stated, NQ minute bars 2019-01 to 2026-11, four variants.

**Result.** 0 of 4 pass: the 2-minute version makes -$0.71 +-2.62 per MNQ on 4,281 trades (gross +$1.33, 2 of 8 years); the 10-minute version +$4.47 +-6.88, 3 of 8 years. The 2-minute indicator holds the same side as a 26 / 100 on 1-minute 99.6 % of the time.

**Verdict.** As implemented here, the multi-timeframe trick is only a longer lookback; profit exists only on wide-range days and a 10:30 day classifier does not rescue it.

## L0297 · Bandy daily mean-reversion swing rules

*entry · NQ; ES; SPY; QQQ · Daily · closed: one market regime only · 2026-11 · bar or data study*

*As reported, not re-verified: 48 trades · 81 % wins*

![Daily oversold swing: buy the close when the 2-period RSI is under 10, hold up to 5 days](../charts/L0297.svg)

**Idea.** Daily swing rules from Bandy's Mean Reversion Trading Systems: buy the 16:00 close after an oversold reading (2-period RSI under 10, z-score, internal bar strength, DV2), hold up to 5 days with no stop.

**Test.** NQ and ES daily bars 2023 to 2026 against 2,000 random long holds of the same length, then SPY from 1993 and QQQ from 1999.

**Result.** 0 of 10 long cells pass. RSI(2) under 10 made +$63.8k and +$164.7k per NQ contract (2023-24 and 2025-26, 48 trades, 81 % wins, t 2.5) but failed the placebo in 2023-24, lost $4k in 2019-22 and does not hold up on the long SPY and QQQ history. Every short mirror loses, and stops of $500 to $2,000 per micro only cut profit.

**Verdict.** Not an edge as implemented here; the one survivor is a separate daily dip rule.

## L0298 · Bollinger (20, 2) mean reversion

*entry · NQ; ES · 5-min · closed: no edge · 2026-11*

*As reported, not re-verified: 4,753 trades*

![Bollinger fade: buy a close below the lower band, exit at the middle band](../charts/L0298.svg)

**Idea.** Fade a close outside the Bollinger band back to the middle band with a 2 ATR stop.

**Test.** Pre-stated, 2019-01 to 2026-11.

**Result.** NQ +$0.71 plus or minus 2.14 per micro contract on 4,753 trades; ES -$2.41; long-only on NQ +$2.97 plus or minus 3.17.

**Verdict.** No edge as implemented here.

## L0299 · Double break of the 15-minute opening range

*entry · NQ; ES · 15-min range, 5-min closes · closed: one market regime only · 2026-11*

*As reported, not re-verified: 670 trades*

![Double break of the opening range: sell the close below the range after a failed break above](../charts/L0299.svg)

**Idea.** After the opening range breaks one way and then closes through the other side, enter with the second break and hold to 15:55; a sibling rule fades the first break to the far edge.

**Test.** Pre-stated, NQ and ES 2019-01 to 2026-11.

**Result.** As implemented here, second-break entry: NQ 670 trades +$12.80 +-8.27 per micro (+$3.81 to 2024, +$43.47 from 2025), ES -$0.47. First-break fade: NQ -$0.61 on 1,511, ES -$3.09. NQ breaks both sides on 38 % of days by 5-minute closes, not the 66 % claimed.

**Verdict.** A lean at most, carried by 2025-26.

## L0300 · First day of the month long (Max Dama primer)

*entry · SPY; ES; NQ · Daily and 11:00 to close · closed: no edge · 2026-11*

*As reported, not re-verified: 62 % wins*

![First day of the month: buy the last close of the month, sell the next close](../charts/L0300.svg)

**Idea.** Buy for the first trading day of the month (close to close), or buy at 11:00 on the first day when both the last afternoon of the prior month and the first morning were negative, as claimed in 'Max Dama on Automated Trading'.

**Test.** Pre-stated test on SPY 2016-01 to 2026-08 (127 month starts) and ES and NQ 2019 to 2026 (94).

**Result.** SPY first day +0.153% versus +0.052% on other days (z 1.1, 62% winners); ES +0.092% versus +0.064% and NQ +0.108% versus +0.080% (z 0.2 each); in 2023 to 2026 the first day was below an average day on both futures. The 11:00 variant had only 23 events in 8 years (ES z 0.9, NQ z -0.05).

**Verdict.** Not supported as implemented here: the win rate survives but the size does not, and the 11:00 variant has too few events to ever read.

## L0301 · Moves in twos (second leg after a pullback)

*study · NQ; ES · 5-min · closed: no edge · 2026-11*

**Idea.** After one leg and a pullback, expect a second leg to a new extreme, about the size of the first (a measured move).

**Test.** ATR zigzag legs of 1, 2 and 3 ATR on 5-minute NQ and ES bars, counted.

**Result.** The pullback holds and makes a new extreme about 38 % of the time after one leg and 37 % after two; the second-to-first leg size ratio declines smoothly with no bump at 1.0.

**Verdict.** Not supported; if real it is far too small to trade.

## L0302 · O'Neil market timing on index futures

*gate · QQQ; SPY; IWM; DIA; NQ · Daily and weekly · closed: no edge · 2026-11*

**Idea.** Ideas from How to Make Money in Stocks: stand aside from longs when there are five or more distribution days in 25 sessions, and each week hold the strongest index long against the weakest short.

**Test.** Daily ETF bars 2017-06 to 2026-10; the distribution gate on 16 strategy cells; the leaders long-short at three lookbacks.

**Result.** Distribution gate: 0 of 16 cells pass on QQQ (1 of 16 on SPY); the pressure state covers 73 percent of sessions since 2023 and every long strategy tested is profitable inside it. Leaders long-short: 0 of 3; the 60-session version made -25.5 basis points a week since 2023.

**Verdict.** Fails as implemented here; the follow-through day was closed untested and daily base breakouts remain untested.

## L0303 · Opening-range break fade inside yesterday's range

*entry · NQ; ES · 15-min · closed: one market regime only · 2026-11*

![Opening-range fade: sell a break of the range edge nearer yesterday's high, target the range midpoint](../charts/L0303.svg)

**Idea.** When the 09:30-09:45 range sits inside yesterday's range, fade a break of the edge nearer the previous-day level back to the range midpoint, stop three times the target.

**Test.** Pre-stated, 2019-01 to 2026-11.

**Result.** NQ 84 trades +$10.34 plus or minus 5.99 per MNQ, but +$1.84 to 2024 and +$32.89 from 2025; ES 88 trades +$3.95 plus or minus 3.22, 4 of 8 years.

**Verdict.** About 11 trades a year and the profit is 2025-26 only; not a pass.

## L0304 · Overnight move confirmed by the first 15 minutes

*study · NQ; ES · 09:45 to 11:00 · closed: no edge · 2026-11*

**Idea.** A large overnight move that the first 15 minutes confirm (or reject) predicts the rest of the morning.

**Test.** Signed 09:45 to 11:00 return after overnight moves of at least 1 standard deviation, 2019-2026.

**Result.** t -0.8 and -0.5 on NQ, +0.9 and +0.2 on ES.

**Verdict.** Not supported either way.

## L0305 · Pivot Boss floor pivots and Camarilla levels

*entry · NQ; ES · Intraday, prior-day levels · closed: no edge · 2026-11*

![Camarilla fade: sell when price rises to the H3 level set from yesterday's range](../charts/L0305.svg)

**Idea.** Rules from the book Secrets of a Pivot Boss: use the width of yesterday's pivot range to forecast today's range, fade the Camarilla H3/L3 levels, trade breaks of H4/L4, and use the two-day pivot-range relationship as a day bias.

**Test.** Pre-registered test on NQ and ES 2018 to 2026 with prior regular-session levels and shifted-level placebos; 10 trade cells.

**Result.** 0 of 10 trade cells pass. Pivot-range width does not forecast range or open-to-close efficiency (rank correlation about 0, partial t 0.2). Camarilla fade and break were positive on NQ in 2018-22 (+$200 and +$175 a trade) but negative or mixed since 2023 and do not beat shifted-level placebos.

**Verdict.** No edge as implemented here; do not re-test floor pivots, Camarilla or pivot-range width on regular-session levels.

## L0306 · Range-context gates and trap depth on failed breakouts

*gate · NQ; ES · 5-min · closed: no edge · 2026-11*

*As reported, not re-verified: 138 trades*

![Failed breakout from a tight range: the tested gates read how price entered the range](../charts/L0306.svg)

**Idea.** On a tight-range failed-breakout fade, skip fades in the direction price entered the range, require a one-sided range, and prefer shallow, quick failures.

**Test.** 3,121 base trades on NQ and ES, pre-stated, results in units of risk.

**Result.** Entry-direction gate +0.028 R (z 0.6) with the wrong sign on the main NQ short cell; imbalance gate fires on 138 trades, -0.089 R; deep failures beat shallow ones by +0.079 R gross (z 1.5), the opposite of the claim.

**Verdict.** Range context and trap depth carry no usable information in mechanical form.

## L0307 · SMC dealing-range composite

*entry · NQ; ES; 6E · 60- and 240-min · closed: no edge · 2026-11*

![Dealing-range composite: buy in the lower half of the range after a sweep of a prior low at an order block](../charts/L0307.svg)

**Idea.** A smart-money composite: trade from the premium or discount half of a dealing range using a turtle-soup sweep and an order block.

**Test.** Pre-registered test on NQ, ES and the euro future at two bar sizes, with shifted order-block controls.

**Result.** Fails 6 of 6 as implemented here; the best day t is -0.34, a shifted order block does as well or better, and the 50 percent line changes no trades.

**Verdict.** Null as implemented here; no further tests of ICT or smart-money composites are planned.

## L0308 · Stochastic pullback with SMA 20 / 50 trend

*entry · NQ; ES · 5-min · closed: no edge · 2026-11*

*As reported, not re-verified: 4,046 trades*

![Stochastic pullback: with the 20 above the 50 average, buy when stochastic turns up from oversold](../charts/L0308.svg)

**Idea.** With the 20 above the 50 simple average, buy when stochastic (5,3) turns up from oversold (mirror for shorts).

**Test.** Pre-stated, 2019-01 to 2026-11.

**Result.** NQ -$2.08 per micro on 4,046 trades (1 of 8 years); ES -$3.86.

**Verdict.** Confirms the source thread's own no-edge finding.

## L0309 · The author's own EMA and Laguerre-RSI line, long rule on index futures

*entry · NQ; ES · 15-min to daily · closed: no edge · 2026-11*

*As reported, not re-verified: 19,549 trades*

![Indicator-line breakout: buy when the close gets well above the line, exit on a close under it](../charts/L0309.svg)

**Idea.** The author's own 2024 indicator: a line made of an EMA nudged by a Laguerre RSI; buy when the close first gets about 0.7 to 0.8 ATR above the line with low choppiness, exit on a close 0.6 ATR under it or on an ATR bracket.

**Test.** Exact port at default settings, 2019-01 to 2026-09, 16 cells (two variants, NQ and ES, 15-minute to daily) each against 20 random long-entry runs with the same exits.

**Result.** 0 of 16 cells pass. All cells together make +$188.8k on 19,549 trades against +$172.8k for the average random run. The colour of the line has no forward information: the largest t in 128 comparisons is 1.28.

**Verdict.** A generic EMA-plus-ATR breakout whose profit is the market's rise; useful as a display tool, not a signal.

## L0310 · Reddit ETH 1-hour long-only trend system

*entry · ETH · 1-hour · closed: one market regime only · 2026-12*

*As reported, not re-verified: 550 trades · 39 % wins*

![Hourly trend breakout: buy a break above the channel high when the daily trend is up, with a 12 % stop](../charts/L0310.svg)

**Idea.** A long-only ETH perpetual system from a Reddit post with private rules; the generic replica buys a channel (Donchian) breakout or EMA cross when the daily close is above its 20- or 50-day average, with a 12% stop.

**Test.** 10 pre-stated cells on hourly ETH 2016 to 2026 with fees, funding and 0.15% slippage, against filter-matched random entries.

**Result.** Over 2016-26 with no slippage it resembled the post (61% a year on 550 trades) but with a 39% win rate and drawdowns of 45 to 76%, and the profit was 2017, 2020 and a few trades. On perpetuals 2020-26 all 10 cells were positive and 7 beat 95% of random entries, but in 2024-26 every t was below 0.8 and the middle cells made -0.39% and +0.04% a trade.

**Verdict.** The generic version as implemented here fails the pre-stated bar: the edge is old and has faded since 2024.
