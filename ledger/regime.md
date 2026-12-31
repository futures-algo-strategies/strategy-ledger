# Regime and day-type filters

30 rejected ideas. Columns and units are explained in the README.

## L0146 · Do the entry filters destroy value? (control vs filtered)

*study · NQ · 2-min to 5-min · closed: no edge · 2026-08*

**Idea.** Remove the entry filters from the bot's strategies because the unfiltered control copies appeared to earn more.

**ZenTrend.** It compares how fast a short and a longer regression line are moving. The script is open source. [How it is calculated](../zentrend.md)

**Test.** Four filtered-versus-control pairs from simulated-account trade records (89,313 rows), compared on common days and matched instruments.

**Result.** The control copy won 2 of 4 pairs and the filtered copy the other 2. The headline gaps came from days the filtered copy was not running and from different instrument mixes. Only the pair built on ZenTrend (my open-source trend indicator) on 5-minute NQ had a residual: rejected longs +$55.59 a trade (n 187, day-t +1.16).

**Verdict.** The general claim is not supported; the one residual is suggestive, not significant.

## L0147 · ES regime label as a market-wide gate

*gate · NQ; YM; RTY; ES · 5-min · closed: no edge · 2026-08*

**Idea.** Use ES regime labels (trend, volatility, session) as a gate on trades in the other index futures.

**Test.** ES regime timeline of 121,856 bars 2018-09 to 2026-08 applied to non-ES trades, 52 contrasts.

**Result.** Nothing clears the multiple-test bar (best t 2.71 against 3.30 needed).

**Verdict.** Null; log, do not gate.

**Replay runs.** Every replay-engine run tied to this idea, computed for this edition: one contract a trade, after $3.98 a round trip, whole trade list. "Windows" is the number of contract periods in the list. See the README for the definitions. The viewer (`index.html`) shows a board and an equity curve for each row.

| Run | Market | Windows | Trades | Wins | Net P&L | $ a trade | Profit factor | Sharpe | Max drawdown | Avg win | Avg loss | Largest win | Largest loss | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Stacked-averages trend rule, unchanged, four index futures (base rule) | NQ | 31 | 4,083 | 41 % | +$151,825 | +$37 | 1.11 | 0.84 | -$34,112 | +$961 | -$595 | +$5,486 | -$4,374 | +2.35 |
| Stacked-averages trend rule, unchanged, four index futures (base rule) | ES | 31 | 4,616 | 39 % | +$29,703 | +$6 | 1.03 | 0.25 | -$32,535 | +$578 | -$353 | +$6,971 | -$6,104 | +0.72 |
| Stacked-averages trend rule, unchanged, four index futures (base rule) | YM | 30 | 3,911 | 38 % | +$21,704 | +$6 | 1.03 | 0.24 | -$29,424 | +$459 | -$276 | +$4,611 | -$4,059 | +0.68 |
| Stacked-averages trend rule, unchanged, four index futures (base rule) | RTY | 30 | 4,129 | 39 % | -$5,098 | -$1 | 0.99 | -0.08 | -$20,765 | +$377 | -$241 | +$3,891 | -$2,779 | -0.21 |


## L0148 · Regime gates on a 5-minute NQ trend long

*gate · NQ · 5-min · retracted: one market regime only · 2026-08 · replay engine*

*As reported, not re-verified: 210 trades*

![Hurst gate: skip a trend long when the Hurst reading says the trend is already strong](../charts/L0148.svg)

**Idea.** On a 5-minute NQ long taken from ZenTrend (my open-source trend indicator), skip trades when the Hurst reading says strong trend (gate A), or trade only in high volatility (gate B).

**ZenTrend.** It compares how fast a short and a longer regression line are moving. The script is open source. [How it is calculated](../zentrend.md)

**Test.** First found on 3,653 back-test trades 2019-2025; then retested in the replay engine on 1,676 signals from 2021-12 to 2026-08 with honest fills.

**Result.** Original: gate A +$24.5 a trade on 57 % of trades and gate B +$43.1. Retest: gate A keeps exactly 57 % and makes +$16.16 against -$3.74 ungated over the whole span, adding in each year 2022 to 2025, but in 2026 it makes -$15.85 against +$4.67 ungated on 210 trades. Gate B makes -$21.34.

**Verdict.** Gate A was a real historical effect that stopped working in the newest year and gate B does not replicate; do not deploy.

**Replay runs.** Every replay-engine run tied to this idea, computed for this edition: one contract a trade, after $3.98 a round trip, whole trade list. "Windows" is the number of contract periods in the list. See the README for the definitions. The viewer (`index.html`) shows a board and an equity curve for each row.

| Run | Market | Windows | Trades | Wins | Net P&L | $ a trade | Profit factor | Sharpe | Max drawdown | Avg win | Avg loss | Largest win | Largest loss | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5-minute NQ trend long, ungated, regime readings logged (base rule) | NQ | 6 | 576 | 42 % | -$2,697 | -$5 | 0.98 | -0.08 | -$26,026 | +$689 | -$507 | +$1,901 | -$709 | -0.17 |


## L0149 · Time-of-day filters as an edge source

*gate · n/a · n/a · closed: did not hold out of sample · 2026-08 · bar or data study*

*As reported, not re-verified: 44 % wins*

**Idea.** Keep only the hours in which a strategy did well in sample.

**ZenTrend.** It compares how fast a short and a longer regression line are moving. The script is open source. [How it is calculated](../zentrend.md)

**Test.** Repeated across a key-bar study with ZenTrend (my open-source trend indicator), a levels short on NQ, hour slices of a Heikin-Ashi reversal and regime cuts of a wick-wall rule.

**Result.** Every hour pattern that looked good in sample inverted out of sample (the ZenTrend key-bar filter went from 57 % to 44 % wins).

**Verdict.** Hour slicing is where false edges are born; structural anchors survive and clocks do not.

## L0150 · Trend-strength gate on key-bar fades

*gate · n/a · 1-min, 2-min · closed: no edge · 2026-08*

**Idea.** Take the key-bar fade (a fade of a large-bodied bar) only when a trend-strength measure passes a threshold.

**Test.** Tested on the 1-minute and 2-minute key-bar fade simulations.

**Result.** Rejected on both timeframes; smaller targets were catastrophic on the 1-minute chart and requiring a touch of a low-volume node hurt the runner.

**Verdict.** The fade did not care how strong the trend was.

## L0151 · Washout gate for the Laguerre-RSI curl

*gate · ES · 5-min · closed: data or code error · 2026-08*

![Washout gate: buy when the Laguerre RSI curls up after a washout instead of in an up-trend](../charts/L0151.svg)

**Idea.** A second-generation gate that takes the Laguerre-RSI curl entry after a washout rather than in an uptrend.

**Test.** Stitched past-year ES with bracket exits and a 15-minute timer exit.

**Result.** With 1.5 ATR brackets: 51.4 % wins and -$230 in total on 1,881 trades. With its native 15-minute timer: -$10.78 a trade and 42.9 % wins on 1,880 trades. The original t of 3.84 was measured against the within-day mean, and washout signals cluster on down days.

**Verdict.** The apparent edge was a demeaning artifact; removed from the indicator.

## L0152 · EMA cross taken only outside the VWAP 1-sigma band

*gate · NQ; ES; YM; RTY · 2-min · retracted: data or code error · 2026-09 · replay engine*

![EMA cross outside the VWAP band: buy the 8/21 EMA cross only when the prior close is beyond the one-sigma band](../charts/L0152.svg)

**Idea.** Take the chop-gated EMA 8/21 cross only when the prior close is outside the one-standard-deviation band around VWAP, a regime found by an automated miner.

**Test.** Miner discovery and holdout, then a 122-window replay-engine campaign with placebo and a tick-through arm.

**Result.** In the replay engine the outside-band arm made NQ +$455 a contract against +$196 ungated and +$228 placebo, and passed tick-through. A second mined column then showed the cause: a zero-width band means VWAP had just reset, and the fills were at stale pre-gap quotes.

**Verdict.** Retracted as the stale-quote gap-fill artifact, even though miner, placebo and engine had all passed.

**Replay runs.** Every replay-engine run tied to this idea, computed for this edition: one contract a trade, after $3.98 a round trip, whole trade list. "Windows" is the number of contract periods in the list. See the README for the definitions. The viewer (`index.html`) shows a board and an equity curve for each row.

| Run | Market | Windows | Trades | Wins | Net P&L | $ a trade | Profit factor | Sharpe | Max drawdown | Avg win | Avg loss | Largest win | Largest loss | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cross taken only outside VWAP 1-sigma band, 5-minute chart | NQ | 31 | 256 | 27 % | +$117,306 | +$458 | 4.05 | 1.38 | -$3,200 | +$2,291 | -$205 | +$17,106 | -$819 | +4.03 |
| Cross taken only outside VWAP 1-sigma band, 5-minute chart | ES | 31 | 226 | 30 % | +$67,951 | +$301 | 4.30 | 1.51 | -$1,890 | +$1,302 | -$130 | +$5,759 | -$891 | +4.50 |
| Cross taken only outside VWAP 1-sigma band, 5-minute chart | YM | 30 | 297 | 29 % | +$37,483 | +$126 | 2.80 | 1.25 | -$2,136 | +$686 | -$98 | +$5,711 | -$429 | +3.55 |
| Cross taken only outside VWAP 1-sigma band, 5-minute chart | RTY | 30 | 267 | 29 % | +$31,037 | +$116 | 3.32 | 1.26 | -$968 | +$570 | -$71 | +$6,191 | -$364 | +3.55 |
| Cross taken only outside VWAP 1-sigma band, stale-quote guard on | NQ | 31 | 257 | 25 % | +$17,322 | +$67 | 1.34 | 0.45 | -$8,045 | +$1,078 | -$268 | +$6,006 | -$4,529 | +1.29 |
| Cross taken only outside VWAP 1-sigma band, stale-quote guard on | ES | 31 | 226 | 26 % | +$4,801 | +$21 | 1.14 | 0.16 | -$10,260 | +$670 | -$213 | +$5,759 | -$3,941 | +0.47 |
| Cross taken only outside VWAP 1-sigma band, stale-quote guard on | YM | 30 | 298 | 27 % | +$6,964 | +$23 | 1.26 | 0.46 | -$4,991 | +$421 | -$123 | +$1,801 | -$849 | +1.27 |
| Cross taken only outside VWAP 1-sigma band, stale-quote guard on | RTY | 30 | 267 | 28 % | +$10,482 | +$39 | 1.62 | 0.80 | -$3,830 | +$360 | -$88 | +$1,941 | -$1,169 | +2.23 |
| Cross taken only outside VWAP 1-sigma band, strict trade-through fills | NQ | 31 | 248 | 26 % | +$116,093 | +$468 | 4.08 | 1.37 | -$3,220 | +$2,367 | -$206 | +$17,086 | -$819 | +4.01 |
| Cross taken only outside VWAP 1-sigma band, strict trade-through fills | ES | 31 | 214 | 29 % | +$66,998 | +$313 | 4.37 | 1.49 | -$1,890 | +$1,401 | -$131 | +$5,759 | -$891 | +4.45 |
| Cross taken only outside VWAP 1-sigma band, strict trade-through fills | YM | 30 | 288 | 28 % | +$36,829 | +$128 | 2.84 | 1.24 | -$1,873 | +$702 | -$97 | +$5,711 | -$429 | +3.51 |
| Cross taken only outside VWAP 1-sigma band, strict trade-through fills | RTY | 30 | 253 | 27 % | +$28,513 | +$113 | 3.19 | 1.18 | -$1,044 | +$602 | -$71 | +$6,191 | -$364 | +3.31 |
| Cross with chop threshold 45, no band gate | NQ | 31 | 2,830 | 23 % | +$160,277 | +$57 | 1.36 | 1.33 | -$10,927 | +$943 | -$205 | +$17,106 | -$1,789 | +3.79 |
| Cross with chop threshold 45, no band gate | ES | 31 | 2,675 | 20 % | +$59,541 | +$22 | 1.24 | 0.97 | -$7,892 | +$557 | -$115 | +$5,759 | -$979 | +2.76 |
| Cross with chop threshold 45, no band gate | YM | 30 | 3,084 | 21 % | +$10,706 | +$3 | 1.05 | 0.26 | -$11,560 | +$342 | -$87 | +$5,711 | -$819 | +0.72 |
| Cross with chop threshold 45, no band gate | RTY | 30 | 3,388 | 20 % | +$3,166 | +$1 | 1.02 | 0.09 | -$19,894 | +$279 | -$69 | +$6,191 | -$534 | +0.26 |
| Cross with chop threshold 45, only outside VWAP band | NQ | 31 | 778 | 23 % | +$124,539 | +$160 | 2.02 | 1.35 | -$8,460 | +$1,360 | -$204 | +$17,106 | -$1,789 | +3.88 |
| Cross with chop threshold 45, only outside VWAP band | ES | 31 | 756 | 22 % | +$66,454 | +$88 | 1.97 | 1.34 | -$3,114 | +$827 | -$115 | +$5,759 | -$891 | +3.83 |
| Cross with chop threshold 45, only outside VWAP band | YM | 30 | 880 | 22 % | +$34,793 | +$40 | 1.60 | 1.08 | -$2,598 | +$469 | -$84 | +$5,711 | -$429 | +3.03 |
| Cross with chop threshold 45, only outside VWAP band | RTY | 30 | 858 | 24 % | +$27,710 | +$32 | 1.60 | 1.03 | -$4,085 | +$366 | -$71 | +$6,191 | -$494 | +2.88 |
| Cross with chop threshold 50, no band gate | NQ | 31 | 6,030 | 22 % | +$130,306 | +$22 | 1.14 | 0.88 | -$31,387 | +$820 | -$199 | +$17,106 | -$1,789 | +2.52 |
| Cross with chop threshold 50, no band gate | ES | 31 | 5,874 | 20 % | +$14,184 | +$2 | 1.03 | 0.19 | -$32,799 | +$472 | -$113 | +$5,759 | -$979 | +0.55 |
| Cross with chop threshold 50, no band gate | YM | 30 | 6,515 | 20 % | -$16,935 | -$3 | 0.96 | -0.32 | -$31,675 | +$316 | -$83 | +$5,711 | -$819 | -0.90 |
| Cross with chop threshold 50, no band gate | RTY | 30 | 6,858 | 20 % | -$21,530 | -$3 | 0.94 | -0.52 | -$39,046 | +$260 | -$69 | +$6,191 | -$699 | -1.44 |
| Cross with chop threshold 50, only outside VWAP band | NQ | 31 | 1,544 | 23 % | +$138,525 | +$90 | 1.61 | 1.39 | -$10,010 | +$1,038 | -$191 | +$17,106 | -$1,789 | +3.98 |
| Cross with chop threshold 50, only outside VWAP band | ES | 31 | 1,471 | 21 % | +$65,708 | +$45 | 1.52 | 1.23 | -$5,366 | +$615 | -$109 | +$5,759 | -$891 | +3.50 |
| Cross with chop threshold 50, only outside VWAP band | YM | 30 | 1,721 | 22 % | +$33,225 | +$19 | 1.30 | 0.93 | -$3,622 | +$373 | -$82 | +$5,711 | -$454 | +2.59 |
| Cross with chop threshold 50, only outside VWAP band | RTY | 30 | 1,636 | 22 % | +$20,029 | +$12 | 1.23 | 0.69 | -$8,683 | +$305 | -$69 | +$6,191 | -$494 | +1.92 |
| Cross with chop threshold 61.8, no band gate | NQ | 31 | 13,659 | 21 % | +$149,317 | +$11 | 1.07 | 0.77 | -$41,470 | +$766 | -$195 | +$17,106 | -$1,844 | +2.20 |
| Cross with chop threshold 61.8, no band gate | ES | 31 | 13,853 | 20 % | -$25,472 | -$2 | 0.98 | -0.25 | -$63,320 | +$436 | -$111 | +$5,759 | -$2,241 | -0.72 |
| Cross with chop threshold 61.8, no band gate | YM | 30 | 13,592 | 20 % | -$70,731 | -$5 | 0.92 | -1.03 | -$76,615 | +$299 | -$82 | +$5,711 | -$819 | -2.91 |
| Cross with chop threshold 61.8, no band gate | RTY | 30 | 13,508 | 21 % | -$53,812 | -$4 | 0.93 | -0.92 | -$72,977 | +$252 | -$71 | +$6,191 | -$944 | -2.56 |
| Cross with chop threshold 61.8, only outside VWAP band | NQ | 31 | 3,130 | 22 % | +$128,853 | +$41 | 1.29 | 1.13 | -$14,203 | +$826 | -$183 | +$17,106 | -$1,789 | +3.23 |
| Cross with chop threshold 61.8, only outside VWAP band | ES | 31 | 3,067 | 21 % | +$61,118 | +$20 | 1.24 | 1.03 | -$7,616 | +$494 | -$104 | +$5,759 | -$891 | +2.92 |
| Cross with chop threshold 61.8, only outside VWAP band | YM | 30 | 3,118 | 20 % | +$5,695 | +$2 | 1.03 | 0.14 | -$7,787 | +$328 | -$81 | +$5,711 | -$504 | +0.40 |
| Cross with chop threshold 61.8, only outside VWAP band | RTY | 30 | 2,996 | 22 % | +$18,241 | +$6 | 1.11 | 0.56 | -$15,368 | +$267 | -$68 | +$6,191 | -$494 | +1.54 |
| Cross without chop gate, only outside VWAP band | NQ | 31 | 3,376 | 22 % | +$150,214 | +$44 | 1.32 | 1.29 | -$13,070 | +$823 | -$182 | +$17,106 | -$1,789 | +3.67 |
| Cross without chop gate, only outside VWAP band | ES | 31 | 3,334 | 21 % | +$63,143 | +$19 | 1.23 | 1.04 | -$9,469 | +$485 | -$103 | +$5,759 | -$891 | +2.97 |
| Cross without chop gate, only outside VWAP band | YM | 30 | 3,347 | 20 % | +$3,019 | +$1 | 1.01 | 0.07 | -$7,965 | +$318 | -$81 | +$5,711 | -$504 | +0.21 |
| Cross without chop gate, only outside VWAP band | RTY | 30 | 3,191 | 22 % | +$18,180 | +$6 | 1.11 | 0.55 | -$14,349 | +$263 | -$68 | +$6,191 | -$494 | +1.51 |
| EMA 8/21 cross without chop gate, no band gate | NQ | 31 | 15,098 | 22 % | +$183,445 | +$12 | 1.08 | 0.91 | -$40,984 | +$760 | -$194 | +$17,106 | -$1,844 | +2.59 |
| EMA 8/21 cross without chop gate, no band gate | ES | 31 | 15,482 | 20 % | -$3,193 | $0 | 1.00 | -0.03 | -$53,731 | +$437 | -$110 | +$5,759 | -$2,241 | -0.09 |
| EMA 8/21 cross without chop gate, no band gate | YM | 30 | 14,798 | 20 % | -$78,731 | -$5 | 0.92 | -1.11 | -$87,353 | +$299 | -$82 | +$5,711 | -$819 | -3.13 |
| EMA 8/21 cross without chop gate, no band gate | RTY | 30 | 14,662 | 21 % | -$41,525 | -$3 | 0.95 | -0.68 | -$67,162 | +$253 | -$71 | +$6,191 | -$944 | -1.89 |
| Chop-gated EMA 8/21 cross, no band gate, 5-minute chart (base rule) | NQ | 31 | 651 | 24 % | +$122,139 | +$188 | 2.16 | 1.33 | -$8,556 | +$1,450 | -$214 | +$17,106 | -$1,279 | +3.80 |
| Chop-gated EMA 8/21 cross, no band gate, 5-minute chart (base rule) | ES | 31 | 563 | 25 % | +$74,184 | +$132 | 2.44 | 1.50 | -$3,375 | +$903 | -$121 | +$5,759 | -$891 | +4.31 |
| Chop-gated EMA 8/21 cross, no band gate, 5-minute chart (base rule) | YM | 30 | 743 | 24 % | +$32,183 | +$43 | 1.58 | 0.98 | -$6,241 | +$488 | -$99 | +$5,711 | -$819 | +2.73 |
| Chop-gated EMA 8/21 cross, no band gate, 5-minute chart (base rule) | RTY | 30 | 784 | 22 % | +$23,025 | +$29 | 1.53 | 0.87 | -$4,420 | +$387 | -$71 | +$6,191 | -$534 | +2.41 |
| Chop-gated EMA 8/21 cross, no band gate, stale-quote guard on (base rule) | NQ | 31 | 653 | 23 % | +$20,796 | +$32 | 1.17 | 0.40 | -$13,401 | +$913 | -$238 | +$6,006 | -$4,529 | +1.15 |
| Chop-gated EMA 8/21 cross, no band gate, stale-quote guard on (base rule) | ES | 31 | 564 | 23 % | +$6,618 | +$12 | 1.10 | 0.19 | -$12,358 | +$565 | -$154 | +$5,759 | -$3,941 | +0.54 |
| Chop-gated EMA 8/21 cross, no band gate, stale-quote guard on (base rule) | YM | 30 | 744 | 24 % | +$1,664 | +$2 | 1.03 | 0.08 | -$7,759 | +$361 | -$108 | +$1,801 | -$849 | +0.23 |
| Chop-gated EMA 8/21 cross, no band gate, stale-quote guard on (base rule) | RTY | 30 | 784 | 22 % | +$2,275 | +$3 | 1.05 | 0.14 | -$7,862 | +$290 | -$77 | +$1,941 | -$1,169 | +0.39 |
| Chop-gated EMA 8/21 cross, no band gate, strict trade-through fills (base rule) | NQ | 31 | 633 | 24 % | +$118,846 | +$188 | 2.14 | 1.30 | -$8,581 | +$1,487 | -$216 | +$17,086 | -$1,279 | +3.72 |
| Chop-gated EMA 8/21 cross, no band gate, strict trade-through fills (base rule) | ES | 31 | 529 | 23 % | +$70,632 | +$134 | 2.42 | 1.44 | -$3,347 | +$996 | -$122 | +$5,759 | -$891 | +4.13 |
| Chop-gated EMA 8/21 cross, no band gate, strict trade-through fills (base rule) | YM | 30 | 721 | 24 % | +$30,080 | +$42 | 1.55 | 0.92 | -$6,675 | +$493 | -$99 | +$5,711 | -$819 | +2.57 |
| Chop-gated EMA 8/21 cross, no band gate, strict trade-through fills (base rule) | RTY | 30 | 745 | 20 % | +$18,890 | +$25 | 1.44 | 0.72 | -$4,910 | +$414 | -$72 | +$6,191 | -$534 | +2.00 |
| Cross without chop gate, random keep placebo (control) | NQ | 31 | 6,282 | 22 % | +$75,078 | +$12 | 1.08 | 0.59 | -$35,474 | +$733 | -$193 | +$7,921 | -$1,704 | +1.69 |
| Cross without chop gate, random keep placebo (control) | ES | 31 | 6,471 | 20 % | +$20,208 | +$3 | 1.04 | 0.27 | -$36,624 | +$441 | -$110 | +$5,246 | -$1,104 | +0.78 |
| Cross without chop gate, random keep placebo (control) | YM | 30 | 6,196 | 19 % | -$63,380 | -$10 | 0.85 | -1.49 | -$68,191 | +$289 | -$82 | +$1,921 | -$574 | -4.19 |
| Cross without chop gate, random keep placebo (control) | RTY | 30 | 6,029 | 22 % | -$10,580 | -$2 | 0.97 | -0.28 | -$27,182 | +$249 | -$71 | +$2,091 | -$624 | -0.78 |
| Random keep of 39% of crosses, 5-minute chart (control) | NQ | 31 | 251 | 24 % | +$57,156 | +$228 | 2.50 | 1.11 | -$4,676 | +$1,563 | -$201 | +$7,921 | -$819 | +3.18 |
| Random keep of 39% of crosses, 5-minute chart (control) | ES | 31 | 246 | 28 % | +$42,808 | +$174 | 3.11 | 1.23 | -$2,792 | +$914 | -$115 | +$5,246 | -$441 | +3.57 |
| Random keep of 39% of crosses, 5-minute chart (control) | YM | 30 | 304 | 20 % | +$2,100 | +$7 | 1.08 | 0.14 | -$3,854 | +$445 | -$103 | +$1,741 | -$574 | +0.40 |
| Random keep of 39% of crosses, 5-minute chart (control) | RTY | 30 | 310 | 24 % | +$10,311 | +$33 | 1.63 | 0.77 | -$2,107 | +$350 | -$70 | +$2,091 | -$534 | +2.13 |
| Random keep of 39% of crosses, stale-quote guard on (control) | NQ | 31 | 252 | 23 % | +$11,242 | +$45 | 1.25 | 0.37 | -$9,134 | +$978 | -$234 | +$2,891 | -$3,319 | +1.04 |
| Random keep of 39% of crosses, stale-quote guard on (control) | ES | 31 | 247 | 27 % | +$9,392 | +$38 | 1.36 | 0.45 | -$3,417 | +$541 | -$145 | +$3,984 | -$1,916 | +1.29 |
| Random keep of 39% of crosses, stale-quote guard on (control) | YM | 30 | 304 | 20 % | -$4,600 | -$15 | 0.83 | -0.36 | -$5,680 | +$384 | -$113 | +$1,376 | -$674 | -1.00 |
| Random keep of 39% of crosses, stale-quote guard on (control) | RTY | 30 | 310 | 24 % | +$3,501 | +$11 | 1.21 | 0.38 | -$2,442 | +$267 | -$72 | +$1,126 | -$534 | +1.06 |
| Random keep of 39% of crosses, strict trade-through fills (control) | NQ | 31 | 242 | 24 % | +$57,367 | +$237 | 2.55 | 1.11 | -$4,642 | +$1,598 | -$202 | +$7,921 | -$819 | +3.21 |
| Random keep of 39% of crosses, strict trade-through fills (control) | ES | 31 | 228 | 26 % | +$41,005 | +$180 | 3.10 | 1.18 | -$2,646 | +$1,026 | -$116 | +$5,246 | -$441 | +3.42 |
| Random keep of 39% of crosses, strict trade-through fills (control) | YM | 30 | 296 | 19 % | +$987 | +$3 | 1.04 | 0.07 | -$4,430 | +$453 | -$104 | +$1,741 | -$574 | +0.19 |
| Random keep of 39% of crosses, strict trade-through fills (control) | RTY | 30 | 294 | 24 % | +$9,485 | +$32 | 1.60 | 0.72 | -$2,139 | +$361 | -$71 | +$2,091 | -$534 | +2.01 |


## L0153 · SPY BULL / BEAR / FLAT label as a long / short gate

*gate · SPY; ES; NQ; YM · 5-min · closed: no edge · 2026-09 · replay engine*

![Direction label gate: longs only while the SPY label says BULL, shorts only while it says BEAR](../charts/L0153.svg)

**Idea.** Allow longs only when a 35-bar slope plus Laguerre RSI label on SPY says BULL and shorts only when it says BEAR.

**Test.** Five years of SPY regular hours plus 33 recent sessions; as an ES entry; as a gate on 32 replay-engine trade sets.

**Result.** Forward BULL minus BEAR spread is about 0 basis points; as an entry +0.4 tick after one tick of cost; as a gate 0 cells where with-label beats against, and shorts taken with the BEAR label are significantly worse.

**Verdict.** The label describes the tape after the fact; null for longs and backwards for shorts.

**Replay runs.** Every replay-engine run tied to this idea, computed for this edition: one contract a trade, after $3.98 a round trip, whole trade list. "Windows" is the number of contract periods in the list. See the README for the definitions. The viewer (`index.html`) shows a board and an equity curve for each row.

| Run | Market | Windows | Trades | Wins | Net P&L | $ a trade | Profit factor | Sharpe | Max drawdown | Avg win | Avg loss | Largest win | Largest loss | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ignored-signal flow entry (QQQ version), 5-minute bars (base rule) | NQ | 31 | 7,125 | 47 % | +$56,458 | +$8 | 1.03 | 0.31 | -$28,932 | +$506 | -$440 | +$14,291 | -$5,254 | +0.90 |
| ZenTrend long entry, 5-minute bars (base rule) | NQ | 31 | 2,859 | 43 % | -$15,144 | -$5 | 0.98 | -0.17 | -$24,630 | +$571 | -$441 | +$2,611 | -$1,969 | -0.48 |
| Inverted wick-reversal entry, 2-minute bars (base rule) | NQ | 31 | 1,893 | 32 % | -$1,779 | -$1 | 0.99 | -0.05 | -$9,818 | +$322 | -$150 | +$1,806 | -$1,439 | -0.14 |
| Laguerre RSI curl long with compression veto, 5-minute bars (base rule) | NQ | 31 | 4,468 | 42 % | +$146,567 | +$33 | 1.08 | 0.70 | -$39,361 | +$1,007 | -$668 | +$10,741 | -$6,269 | +2.00 |
| Laguerre RSI curl long with compression veto, 5-minute bars (base rule) | ES | 31 | 4,491 | 40 % | +$62,063 | +$14 | 1.06 | 0.52 | -$30,761 | +$586 | -$363 | +$7,121 | -$2,741 | +1.48 |
| Laguerre RSI curl long with compression veto, 5-minute bars (base rule) | YM | 30 | 4,374 | 38 % | +$8,221 | +$2 | 1.01 | 0.10 | -$29,320 | +$429 | -$265 | +$4,626 | -$1,874 | +0.29 |
| Laguerre RSI curl long with compression veto, 5-minute bars (base rule) | RTY | 30 | 4,215 | 38 % | -$30,166 | -$7 | 0.95 | -0.47 | -$37,905 | +$360 | -$235 | +$2,781 | -$1,419 | -1.30 |
| Multi-timeframe Laguerre RSI entry, 2-minute bars (base rule) | NQ | 31 | 5,667 | 35 % | -$1,145 | $0 | 1.00 | -0.01 | -$92,699 | +$739 | -$396 | +$5,611 | -$5,034 | -0.02 |
| Multi-timeframe Laguerre RSI entry, 2-minute bars (base rule) | ES | 31 | 5,555 | 34 % | +$45,641 | +$8 | 1.06 | 0.59 | -$16,126 | +$428 | -$210 | +$6,334 | -$3,404 | +1.70 |
| Multi-timeframe Laguerre RSI entry, 2-minute bars (base rule) | YM | 30 | 5,860 | 34 % | -$7,408 | -$1 | 0.99 | -0.13 | -$23,559 | +$313 | -$160 | +$3,141 | -$769 | -0.36 |
| Multi-timeframe Laguerre RSI entry, 2-minute bars (base rule) | RTY | 30 | 4,965 | 33 % | -$46,556 | -$9 | 0.91 | -1.02 | -$48,035 | +$283 | -$153 | +$1,576 | -$1,544 | -2.78 |
| Short entries at price levels, 2-minute bars (base rule) | ES | 31 | 4,150 | 46 % | -$49,855 | -$12 | 0.89 | -1.17 | -$56,862 | +$211 | -$203 | +$884 | -$579 | -3.36 |
| Volume-profile point-of-control magnet entry, 5-minute bars (base rule) | NQ | 31 | 31,589 | 31 % | -$325,554 | -$10 | 0.94 | -1.53 | -$333,444 | +$476 | -$231 | +$4,991 | -$3,864 | -4.38 |
| Volume-profile point-of-control magnet entry, 5-minute bars (base rule) | ES | 31 | 32,310 | 30 % | -$331,719 | -$10 | 0.89 | -2.74 | -$336,609 | +$273 | -$132 | +$1,571 | -$529 | -7.89 |
| Volume-profile point-of-control magnet entry, 5-minute bars (base rule) | YM | 30 | 26,564 | 31 % | -$189,815 | -$7 | 0.87 | -3.12 | -$192,333 | +$161 | -$82 | +$1,086 | -$289 | -8.82 |
| Volume-profile point-of-control magnet entry, 5-minute bars (base rule) | RTY | 30 | 31,462 | 30 % | -$302,914 | -$10 | 0.86 | -3.68 | -$304,644 | +$191 | -$95 | +$2,206 | -$1,259 | -10.28 |
| Random entries, 2-minute bars, NQ and ES (control) | NQ | 31 | 34,333 | 39 % | -$424,710 | -$12 | 0.87 | -3.45 | -$428,377 | +$215 | -$158 | +$1,796 | -$4,909 | -9.84 |
| Random entries, 2-minute bars, NQ and ES (control) | ES | 31 | 35,071 | 37 % | -$339,083 | -$10 | 0.83 | -4.30 | -$345,480 | +$131 | -$93 | +$1,571 | -$2,141 | -12.32 |
| Random entries, 2-minute bars, YM and RTY (control) | NQ | 31 | 34,333 | 39 % | -$424,710 | -$12 | 0.87 | -3.45 | -$428,377 | +$215 | -$158 | +$1,796 | -$4,909 | -9.84 |
| Random entries, 2-minute bars, YM and RTY (control) | ES | 31 | 35,071 | 37 % | -$339,083 | -$10 | 0.83 | -4.30 | -$345,480 | +$131 | -$93 | +$1,571 | -$2,141 | -12.32 |
| Random entries, 2-minute bars, YM and RTY (control) | YM | 30 | 30,486 | 37 % | -$290,814 | -$10 | 0.75 | -6.92 | -$292,445 | +$78 | -$61 | +$726 | -$3,239 | -19.41 |
| Random entries, 2-minute bars, YM and RTY (control) | RTY | 30 | 30,619 | 36 % | -$301,189 | -$10 | 0.75 | -6.84 | -$301,295 | +$81 | -$61 | +$1,241 | -$2,424 | -19.07 |
| Random entries, 5-minute bars, NQ and ES (control) | NQ | 31 | 13,572 | 41 % | -$113,852 | -$8 | 0.94 | -1.07 | -$129,594 | +$305 | -$229 | +$2,676 | -$2,779 | -3.06 |
| Random entries, 5-minute bars, NQ and ES (control) | ES | 31 | 14,378 | 40 % | -$119,137 | -$8 | 0.91 | -1.59 | -$134,611 | +$198 | -$145 | +$2,009 | -$1,516 | -4.54 |
| Random long entries with a wide bracket, 5-minute bars (control) | NQ | 31 | 3,448 | 38 % | +$23,517 | +$7 | 1.03 | 0.25 | -$33,975 | +$612 | -$365 | +$1,781 | -$6,234 | +0.72 |
| Random long entries with a wide bracket, 5-minute bars (control) | ES | 31 | 5,491 | 38 % | +$22,208 | +$4 | 1.02 | 0.19 | -$27,670 | +$562 | -$338 | +$3,359 | -$1,741 | +0.54 |


## L0154 · Automated market commentary as an ES signal

*study · ES · 15 min to close · closed: no edge · 2026-10*

**Idea.** Use a stock scanner's machine-written market commentary (a bullish, bearish or neutral label, its flips, and the price levels it states) and a trading bot's regime labels as a direction signal or trade gate.

**Test.** 2,200 session posts over 133 days from March 2026 against ES forward moves, 828 stated-level triggers, and about 29,000 regime records over 120 days as a gate on three strategies.

**Result.** The label predicts nothing at any horizon (t at most 0.9) and agrees with the prior hour's direction 88 percent of the time. Stated targets are hit 47 percent of the time against an equal stop. After fixing a one-hour clock look-ahead, the regime labels are also null. The commentary's factual statements are accurate.

**Verdict.** Null: the commentary describes the tape it just saw.

## L0155 · Channel state as a confirmation gate for other strategies

*gate · NQ; ES · 5-min · closed: no edge · 2026-10*

![Channel-state gate: allow another strategy's entry only when it agrees with the state of a regression channel](../charts/L0155.svg)

**Idea.** Gate other strategies' entries by the regression channel state: with or against the slope, flat, extended, pulled back.

**Test.** 64 stored trade lists by 8 gates, two periods.

**Result.** Hits at the two-period bar equal chance (1 of 487 on the main channel length); no working strategy improves in both periods.

**Verdict.** Null; the only coherent effect is that joining breaks while the channel is flat is worse.

## L0156 · Compression age and NR7 as a volatility forecast

*study · NQ · 1-min and daily · closed: no edge · 2026-10*

**Idea.** Expect a bigger move the longer a squeeze lasts, or the day after the narrowest range in seven days.

**Test.** 930 NQ days; forward range against the same-minute 20-session median.

**Result.** After 30 to 59 minutes of compression the forward range is 0.44 to 0.65 of normal; after NR7 the next day is 0.87 to 0.95.

**Verdict.** Volatility clusters rather than releases.

## L0157 · Divergence-state gate and price-only no-chase gate

*gate · NQ; ES; YM; RTY · 5-min and lower · closed: one market regime only · 2026-10 · replay engine*

![Divergence gate: skip a bot's long entry when an RSI divergence is against it](../charts/L0157.svg)

**Idea.** Skip a bot's entry when an RSI divergence is against it; the price-only control was to skip entries within 0.25 ATR of the 20-bar extreme in the trade's own direction (do not chase).

**Test.** Take-or-skip gate applied to about 150 replay-engine trade lists with shuffled and random gates, then another trader's test on his 10 bots and a first-phase test inside the replay engine.

**Result.** The named RSI gate failed on the 9 primary NQ lists. The no-chase control did as well or better (7 of 9 primary NQ lists, 104 responders against 40 expected), but on another trader's 10 bots 0 of 30 cells passed and it flipped with the period; in the replay engine it hurt one trend bot in both periods and only one flow strategy was consistent.

**Verdict.** Both gates share a 2023+ tilt and do not hold across periods.

**Replay runs.** Every replay-engine run tied to this idea, computed for this edition: one contract a trade, after $3.98 a round trip, whole trade list. "Windows" is the number of contract periods in the list. See the README for the definitions. The viewer (`index.html`) shows a board and an equity curve for each row.

| Run | Market | Windows | Trades | Wins | Net P&L | $ a trade | Profit factor | Sharpe | Max drawdown | Avg win | Avg loss | Largest win | Largest loss | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Channel-breakout rule: skip entries within 0.25 ATR of 20-bar extreme | NQ | 31 | 1,465 | 39 % | +$229,994 | +$157 | 1.28 | 1.03 | -$30,015 | +$1,846 | -$922 | +$24,531 | -$8,594 | +2.91 |
| Channel-breakout rule: skip entries within 0.25 ATR of 20-bar extreme | ES | 31 | 1,501 | 40 % | +$128,601 | +$86 | 1.27 | 1.06 | -$13,157 | +$1,006 | -$527 | +$14,684 | -$2,841 | +3.01 |
| Moving-average cross rule: skip entries within 0.25 ATR of 20-bar extreme | NQ | 31 | 270 | 48 % | +$20,710 | +$77 | 1.23 | 0.40 | -$14,818 | +$858 | -$649 | +$6,201 | -$3,929 | +1.17 |
| Signed tape flow, ignored signal: skip entries within 0.25 ATR of 20-bar extreme | NQ | 31 | 5,821 | 48 % | +$94,797 | +$16 | 1.07 | 0.58 | -$28,058 | +$509 | -$440 | +$14,291 | -$5,254 | +1.65 |
| Signed tape flow, ignored signal: skip entries within 0.25 ATR of 20-bar extreme | ES | 31 | 5,984 | 46 % | +$7,146 | +$1 | 1.01 | 0.07 | -$31,018 | +$298 | -$249 | +$9,034 | -$3,341 | +0.21 |
| Ignored-signal rule on signed tape flow, gate off (base rule) | NQ | 31 | 6,928 | 47 % | +$68,162 | +$10 | 1.04 | 0.38 | -$29,356 | +$498 | -$431 | +$14,291 | -$5,254 | +1.10 |
| Ignored-signal rule on signed tape flow, gate off (base rule) | ES | 31 | 7,188 | 45 % | -$14,846 | -$2 | 0.98 | -0.15 | -$39,356 | +$291 | -$246 | +$9,034 | -$3,341 | -0.42 |


## L0158 · Indicator windows for the scalp bracket

*gate · NQ · 1-min · closed: no edge · 2026-10*

**Idea.** Find any indicator state in which the 0.7 ATR scalp pays: ADX, Choppiness, EMA alignment, ATR percentile, volume ratio, VWAP side, 30-minute move, efficiency ratio, regression drift, noise band, RSI, time of day, day range, gap.

**Test.** 101,000 wick entries and 11,000 random entries.

**Result.** Every bin is 61 to 62 % and -$2 to -$3 a trade in both halves and all years.

**Verdict.** No indicator window makes the scalp pay.

## L0159 · Laguerre RSI curl with a volatility-compression veto

*gate · NQ; ES; YM; RTY · 5-min · retracted: data or code error · 2026-10 · replay engine*

![Curl with a compression veto: take the Laguerre RSI curl only while volatility is not expanding](../charts/L0159.svg)

**Idea.** Take the long entry when the 5-minute Laguerre RSI curls up inside a higher-timeframe up-reading, but skip it when volatility is expanding (short ATR above 1.04 times long ATR), from the observation that the curl works while price consolidates.

**Test.** Bar study 2021 to 2026 with period and hour splits, then replay-engine runs over 122 windows with successively better-matched random controls, and an overnight-only test.

**Result.** Bar study: tight beat wide in every split. Engine: NQ curl +$11.0 a contract, with the veto +$31.1 (7 of 9 years), first read as +5.69 ticks over a compression-matched placebo and named a candidate. That placebo carried an extra veto of its own; with a properly matched random entry the NQ margin is +1.99 ticks and the gate adds +0.40, a fail, and ES is negative. Overnight-only also failed narrowly. Applied to other families the gate hurt breakout entries.

**Verdict.** The candidate status was withdrawn.

**Replay runs.** Every replay-engine run tied to this idea, computed for this edition: one contract a trade, after $3.98 a round trip, whole trade list. "Windows" is the number of contract periods in the list. See the README for the definitions. The viewer (`index.html`) shows a board and an equity curve for each row.

| Run | Market | Windows | Trades | Wins | Net P&L | $ a trade | Profit factor | Sharpe | Max drawdown | Avg win | Avg loss | Largest win | Largest loss | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Compression veto added to the channel breakout, intraday bars | NQ | 31 | 1,143 | 46 % | +$154,806 | +$135 | 1.26 | 0.87 | -$29,446 | +$1,416 | -$945 | +$22,281 | -$3,309 | +2.47 |
| Compression veto added to the channel breakout, intraday bars | ES | 31 | 1,159 | 45 % | +$66,500 | +$57 | 1.19 | 0.66 | -$24,279 | +$799 | -$544 | +$14,509 | -$2,454 | +1.87 |
| Compression veto added to the ignored-signal flow entry | NQ | 31 | 4,533 | 46 % | -$56 | $0 | 1.00 | -0.00 | -$35,372 | +$445 | -$387 | +$7,836 | -$3,804 | -0.00 |
| Compression veto added to the inverted wick reversal | NQ | 31 | 320 | 34 % | -$6,724 | -$21 | 0.79 | -0.58 | -$8,735 | +$231 | -$151 | +$1,186 | -$544 | -1.63 |
| Compression veto added to the level shorts | ES | 31 | 2,486 | 45 % | -$30,607 | -$12 | 0.88 | -0.93 | -$41,068 | +$209 | -$191 | +$884 | -$579 | -2.67 |
| Compression veto added to the stacked-averages cross, fast bars | NQ | 31 | 3,652 | 44 % | +$245,125 | +$67 | 1.14 | 0.91 | -$32,815 | +$1,231 | -$832 | +$34,851 | -$6,084 | +2.60 |
| Compression veto added to the stacked-averages cross, fast bars | ES | 31 | 3,824 | 40 % | +$50,005 | +$13 | 1.05 | 0.33 | -$29,263 | +$712 | -$461 | +$21,721 | -$3,929 | +0.94 |
| Compression veto added to the ZenTrend long | NQ | 31 | 1,457 | 44 % | +$9,966 | +$7 | 1.03 | 0.16 | -$16,881 | +$554 | -$433 | +$2,611 | -$1,544 | +0.45 |
| Curl long with compression veto, crude oil | CL | 59 | 9,931 | 37 % | -$46,835 | -$5 | 0.97 | -0.24 | -$165,487 | +$492 | -$292 | +$18,096 | -$21,264 | -0.58 |
| Curl long with veto, ES, matched-control rerun | ES | 31 | 4,491 | 40 % | +$62,063 | +$14 | 1.06 | 0.52 | -$30,761 | +$586 | -$363 | +$7,121 | -$2,741 | +1.48 |
| Curl long with veto, NQ, matched-control rerun | NQ | 31 | 4,468 | 42 % | +$146,567 | +$33 | 1.08 | 0.70 | -$39,361 | +$1,007 | -$668 | +$10,741 | -$6,269 | +2.00 |
| Curl long with veto, regular hours only | NQ | 31 | 1,323 | 47 % | +$39,544 | +$30 | 1.07 | 0.29 | -$33,077 | +$1,036 | -$871 | +$10,741 | -$4,479 | +0.82 |
| Curl long with veto, regular hours only | ES | 31 | 1,281 | 43 % | +$1,327 | +$1 | 1.00 | 0.02 | -$19,204 | +$623 | -$465 | +$7,121 | -$2,479 | +0.05 |
| Curl long, no veto, ES, matched-control rerun | ES | 31 | 6,611 | 38 % | +$24,526 | +$4 | 1.02 | 0.17 | -$32,144 | +$586 | -$360 | +$7,121 | -$6,129 | +0.50 |
| Curl long, no veto, NQ, matched-control rerun | NQ | 31 | 6,489 | 40 % | +$60,809 | +$9 | 1.02 | 0.24 | -$76,495 | +$1,022 | -$664 | +$10,741 | -$10,119 | +0.68 |
| Curl long, only when ATR ratio at most 0.85 | NQ | 31 | 2,653 | 41 % | +$66,466 | +$25 | 1.07 | 0.43 | -$28,369 | +$993 | -$655 | +$7,096 | -$6,269 | +1.22 |
| Curl long, only when ATR ratio at most 0.85 | ES | 31 | 2,629 | 39 % | +$18,887 | +$7 | 1.03 | 0.21 | -$20,808 | +$589 | -$366 | +$6,709 | -$2,741 | +0.60 |
| Curl long, only when ATR ratio at most 0.85 | YM | 30 | 2,734 | 37 % | -$29,631 | -$11 | 0.94 | -0.48 | -$38,690 | +$425 | -$268 | +$4,091 | -$1,874 | -1.34 |
| Curl long, only when ATR ratio at most 0.85 | RTY | 30 | 2,662 | 39 % | -$310 | $0 | 1.00 | -0.01 | -$19,533 | +$367 | -$234 | +$2,201 | -$1,224 | -0.02 |
| Curl long, skipped when ATR ratio above 1.04 | NQ | 31 | 4,468 | 42 % | +$146,567 | +$33 | 1.08 | 0.70 | -$39,361 | +$1,007 | -$668 | +$10,741 | -$6,269 | +2.00 |
| Curl long, skipped when ATR ratio above 1.04 | NQ | 31 | 4,468 | 42 % | +$146,567 | +$33 | 1.08 | 0.70 | -$39,361 | +$1,007 | -$668 | +$10,741 | -$6,269 | +2.00 |
| Curl long, skipped when ATR ratio above 1.04 | ES | 31 | 4,491 | 40 % | +$62,063 | +$14 | 1.06 | 0.52 | -$30,761 | +$586 | -$363 | +$7,121 | -$2,741 | +1.48 |
| Curl long, skipped when ATR ratio above 1.04 | ES | 31 | 4,491 | 40 % | +$62,063 | +$14 | 1.06 | 0.52 | -$30,761 | +$586 | -$363 | +$7,121 | -$2,741 | +1.48 |
| Curl long, skipped when ATR ratio above 1.04 | YM | 30 | 4,374 | 38 % | +$8,221 | +$2 | 1.01 | 0.10 | -$29,320 | +$429 | -$265 | +$4,626 | -$1,874 | +0.29 |
| Curl long, skipped when ATR ratio above 1.04 | RTY | 30 | 4,215 | 38 % | -$30,166 | -$7 | 0.95 | -0.47 | -$37,905 | +$360 | -$235 | +$2,781 | -$1,419 | -1.30 |
| Curl long, veto threshold loosened to 1.15 | NQ | 31 | 5,150 | 41 % | +$143,288 | +$28 | 1.07 | 0.64 | -$50,906 | +$1,011 | -$662 | +$10,741 | -$6,269 | +1.83 |
| Curl long, veto threshold loosened to 1.15 | ES | 31 | 5,144 | 39 % | +$53,277 | +$10 | 1.05 | 0.43 | -$26,472 | +$579 | -$358 | +$7,121 | -$2,791 | +1.22 |
| Curl long, veto threshold tightened to 0.95 | NQ | 31 | 3,684 | 42 % | +$136,258 | +$37 | 1.09 | 0.71 | -$33,695 | +$1,020 | -$674 | +$10,741 | -$6,269 | +2.02 |
| Curl long, veto threshold tightened to 0.95 | ES | 31 | 3,718 | 39 % | +$21,127 | +$6 | 1.03 | 0.19 | -$24,184 | +$582 | -$365 | +$7,121 | -$2,741 | +0.55 |
| Laguerre RSI curl long, no veto, 5-minute bars | NQ | 31 | 6,489 | 40 % | +$60,809 | +$9 | 1.02 | 0.24 | -$76,495 | +$1,022 | -$664 | +$10,741 | -$10,119 | +0.68 |
| Laguerre RSI curl long, no veto, 5-minute bars | ES | 31 | 6,611 | 38 % | +$24,526 | +$4 | 1.02 | 0.17 | -$32,144 | +$586 | -$360 | +$7,121 | -$6,129 | +0.50 |
| Laguerre RSI curl long, no veto, 5-minute bars | YM | 30 | 6,108 | 38 % | -$21,605 | -$4 | 0.98 | -0.22 | -$45,297 | +$423 | -$269 | +$4,626 | -$4,189 | -0.63 |
| Laguerre RSI curl long, no veto, 5-minute bars | RTY | 30 | 6,004 | 38 % | -$42,511 | -$7 | 0.95 | -0.56 | -$48,938 | +$360 | -$230 | +$2,781 | -$2,859 | -1.55 |
| Laguerre RSI curl long, no veto, crude oil | CL | 59 | 14,739 | 36 % | -$106,721 | -$7 | 0.96 | -0.42 | -$202,980 | +$493 | -$288 | +$18,096 | -$24,624 | -1.02 |
| Laguerre RSI curl long, no veto, NQ and ES | NQ | 31 | 6,489 | 40 % | +$60,809 | +$9 | 1.02 | 0.24 | -$76,495 | +$1,022 | -$664 | +$10,741 | -$10,119 | +0.68 |
| Laguerre RSI curl long, no veto, NQ and ES | ES | 31 | 6,611 | 38 % | +$24,526 | +$4 | 1.02 | 0.17 | -$32,144 | +$586 | -$360 | +$7,121 | -$6,129 | +0.50 |
| Ignored-signal flow entry (QQQ version) unchanged, 5-minute bars (base rule) | NQ | 31 | 7,125 | 47 % | +$56,458 | +$8 | 1.03 | 0.31 | -$28,932 | +$506 | -$440 | +$14,291 | -$5,254 | +0.90 |
| ZenTrend long entry unchanged, 5-minute bars (base rule) | NQ | 31 | 2,859 | 43 % | -$15,144 | -$5 | 0.98 | -0.17 | -$24,630 | +$571 | -$441 | +$2,611 | -$1,969 | -0.48 |
| Inverted wick-reversal entry unchanged, 2-minute bars (base rule) | NQ | 31 | 1,893 | 32 % | -$1,779 | -$1 | 0.99 | -0.05 | -$9,818 | +$322 | -$150 | +$1,806 | -$1,439 | -0.14 |
| Short entries at price levels unchanged, 2-minute bars (base rule) | ES | 31 | 4,150 | 46 % | -$49,855 | -$12 | 0.89 | -1.17 | -$56,862 | +$211 | -$203 | +$884 | -$579 | -3.36 |
| Exactly bracket-matched random long with veto, ES (control) | ES | 31 | 3,766 | 40 % | +$76,599 | +$20 | 1.09 | 0.64 | -$32,643 | +$642 | -$390 | +$7,021 | -$4,004 | +1.82 |
| Exactly bracket-matched random long with veto, NQ (control) | NQ | 31 | 3,744 | 41 % | +$44,084 | +$12 | 1.03 | 0.21 | -$57,493 | +$1,043 | -$710 | +$10,601 | -$6,269 | +0.61 |
| Exactly bracket-matched random long, no veto, ES (control) | ES | 31 | 5,254 | 39 % | +$58,152 | +$11 | 1.05 | 0.44 | -$47,576 | +$619 | -$378 | +$5,321 | -$4,004 | +1.25 |
| Exactly bracket-matched random long, no veto, NQ (control) | NQ | 31 | 5,188 | 40 % | -$53,228 | -$10 | 0.98 | -0.23 | -$118,298 | +$1,025 | -$691 | +$8,271 | -$6,269 | -0.66 |
| Random entries, 0.5 ATR stop, 1.3 ATR target (control) | NQ | 31 | 14,215 | 33 % | -$105,101 | -$7 | 0.94 | -0.94 | -$154,761 | +$345 | -$182 | +$2,676 | -$2,779 | -2.69 |
| Random entries, 0.5 ATR stop, 1.3 ATR target (control) | ES | 31 | 14,389 | 31 % | -$133,431 | -$9 | 0.87 | -2.12 | -$145,739 | +$200 | -$104 | +$2,009 | -$1,591 | -6.07 |
| Random entries, 0.5 ATR stop, 1.3 ATR target (control) | YM | 30 | 13,124 | 31 % | -$129,019 | -$10 | 0.81 | -3.38 | -$129,970 | +$131 | -$74 | +$731 | -$3,239 | -9.45 |
| Random entries, 0.5 ATR stop, 1.3 ATR target (control) | RTY | 30 | 13,010 | 30 % | -$139,395 | -$11 | 0.78 | -4.15 | -$139,549 | +$122 | -$69 | +$861 | -$739 | -11.52 |
| Random entries, 1.0 ATR stop, 1.3 ATR target (control) | NQ | 31 | 13,572 | 41 % | -$113,852 | -$8 | 0.94 | -1.07 | -$129,594 | +$305 | -$229 | +$2,676 | -$2,779 | -3.06 |
| Random entries, 1.0 ATR stop, 1.3 ATR target (control) | ES | 31 | 14,378 | 40 % | -$119,137 | -$8 | 0.91 | -1.59 | -$134,611 | +$198 | -$145 | +$2,009 | -$1,516 | -4.54 |
| Random entries, 1.0 ATR stop, 1.3 ATR target (control) | YM | 30 | 11,159 | 40 % | -$90,738 | -$8 | 0.84 | -2.87 | -$90,899 | +$103 | -$83 | +$731 | -$2,589 | -8.03 |
| Random entries, 1.0 ATR stop, 1.3 ATR target (control) | RTY | 30 | 13,009 | 39 % | -$126,371 | -$10 | 0.83 | -3.10 | -$126,751 | +$121 | -$94 | +$861 | -$1,054 | -8.60 |
| Random entries, 2-minute bars, no veto (control) | NQ | 31 | 34,333 | 39 % | -$424,710 | -$12 | 0.87 | -3.45 | -$428,377 | +$215 | -$158 | +$1,796 | -$4,909 | -9.84 |
| Random entries, 2-minute bars, no veto (control) | ES | 31 | 35,071 | 37 % | -$339,083 | -$10 | 0.83 | -4.30 | -$345,480 | +$131 | -$93 | +$1,571 | -$2,141 | -12.32 |
| Random entries, 2-minute bars, with compression veto (control) | NQ | 31 | 21,623 | 40 % | -$228,890 | -$11 | 0.89 | -2.32 | -$240,889 | +$214 | -$157 | +$1,386 | -$4,909 | -6.65 |
| Random entries, 2-minute bars, with compression veto (control) | ES | 31 | 21,781 | 38 % | -$182,401 | -$8 | 0.85 | -2.98 | -$188,236 | +$131 | -$92 | +$1,571 | -$2,141 | -8.54 |
| Random entries, 5-minute bars, no veto (control) | NQ | 31 | 13,572 | 41 % | -$113,852 | -$8 | 0.94 | -1.07 | -$129,594 | +$305 | -$229 | +$2,676 | -$2,779 | -3.06 |
| Random entries, 5-minute bars, no veto (control) | ES | 31 | 14,378 | 40 % | -$119,137 | -$8 | 0.91 | -1.59 | -$134,611 | +$198 | -$145 | +$2,009 | -$1,516 | -4.54 |
| Random entries, 5-minute bars, with compression veto (control) | NQ | 31 | 8,332 | 42 % | -$66,581 | -$8 | 0.94 | -0.79 | -$75,158 | +$305 | -$230 | +$2,676 | -$2,779 | -2.27 |
| Random entries, 5-minute bars, with compression veto (control) | ES | 31 | 8,745 | 40 % | -$80,443 | -$9 | 0.89 | -1.42 | -$92,086 | +$194 | -$144 | +$2,009 | -$1,141 | -4.05 |
| Random entries, tight stop, crude oil (control) | CL | 59 | 24,485 | 31 % | -$315,290 | -$13 | 0.79 | -3.96 | -$318,137 | +$159 | -$89 | +$2,466 | -$8,874 | -9.64 |
| Random entries, wider stop, crude oil (control) | CL | 59 | 24,472 | 38 % | -$297,299 | -$12 | 0.84 | -3.27 | -$300,015 | +$160 | -$119 | +$2,466 | -$8,874 | -7.92 |
| Random long entries with the curl's bracket (control) | NQ | 31 | 3,448 | 38 % | +$23,517 | +$7 | 1.03 | 0.25 | -$33,975 | +$612 | -$365 | +$1,781 | -$6,234 | +0.72 |
| Random long entries with the curl's bracket (control) | ES | 31 | 5,491 | 38 % | +$22,208 | +$4 | 1.02 | 0.19 | -$27,670 | +$562 | -$338 | +$3,359 | -$1,741 | +0.54 |
| Random long entries, compression veto applied too (control) | NQ | 31 | 2,426 | 38 % | +$11,045 | +$5 | 1.02 | 0.14 | -$26,879 | +$602 | -$367 | +$1,781 | -$6,234 | +0.40 |
| Random long entries, compression veto applied too (control) | ES | 31 | 3,899 | 38 % | +$31,844 | +$8 | 1.04 | 0.31 | -$26,730 | +$564 | -$340 | +$3,359 | -$1,741 | +0.88 |


## L0160 · Squeeze as a gate or size dial on rules that passed

*gate · NQ · 1-min · closed: no edge · 2026-10 · replay engine*

![Squeeze gate: take or size up a rule's entry when it falls inside a squeeze](../charts/L0160.svg)

**Idea.** Take or size up the entries of rules that had passed earlier tests when they occur inside a squeeze.

**Test.** Replay-engine trade lists of eight rules 2023-26 against shuffled tags.

**Result.** In-squeeze entries beat shuffled tags on 0 of 8 rules; compression-tercile sizing 0 of 8.

**Verdict.** No effect.

## L0161 · Volume-weighted average slope as an oscillator or regime

*study · NQ · 1-min · closed: no edge · 2026-10*

**Idea.** Treat the slope of the 1-minute volume-weighted moving average as a z-scored oscillator, or use the sign pattern, ordering, crossings and divergences of the 1-, 5- and 15-minute slopes, to forecast the next 5 to 30 minutes.

**Test.** 671,000 NQ minutes, 24 regime rule cells and 18 divergence cells.

**Result.** The information coefficient is -0.02 to +0.01; 0 of 24 regime cells pass, with long 60-minute holds making +$15 to +$36 a contract in only 5 to 6 of 9 years; 0 of 18 divergence cells pass.

**Verdict.** No forecast in the slope.

## L0162 · ATR 14 floor on the lit-30 fade and a volume-pace fade rule

*gate · MNQ; NQ · 1-min · closed: no edge · 2026-11*

![Volatility floor on a fade: take the fade only when the 1-minute ATR is at least 14 points](../charts/L0162.svg)

**Idea.** Allow the fade (signal, then a 30-second lit window, then a 1-minute candle turn) only when the 1-minute average true range is at least 14 points; the same floor on a volume-pace fade rule.

**Test.** Post-hoc split by ATR band of the fade signals 2019 to 2026, per micro contract net, by session and period; a replica of the volume-pace fade rule scored per trade and per session.

**Result.** Under ATR 14 the fade loses $1 to $2 a micro in every period. At or over the floor, regular hours: +$0.83 (2025) and +$0.50 (2026), under one standard error, and negative in every year 2019 to 2024. For the volume-pace fade rule the floor does not change the per-trade loss (-$1.82 against -$1.95); it only cuts the count, taking the all-hours loss per session at 2 micros from -$477 to -$92.

**Verdict.** The floor stops a known loss; it does not make the rule profitable.

## L0163 · After-hours fades versus regular hours at the same ATR

*study · NQ; MNQ · Session buckets · closed: no edge · 2026-11*

**Idea.** Test the claim that after-hours moves do not follow through even when the ATR is good, so fades there should be skipped.

**Test.** Mechanical trades of a volume-pace fade rule at ATR 14 or more, 2025-01 to 2026-11, outside against regular hours, clustered by day.

**Result.** Outside -$2.41 against regular -$1.99 a micro, a gap inside its margin with the halves disagreeing. The evening (18:00 to 24:00 ET) was the weak part at -$4.13, and fades there went straight to target less often (20.8 % against 26.4 %).

**Verdict.** The pre-stated bar is not met mechanically; the evening is the only consistently weak part.

## L0164 · Consolidation and run-speed filters on a volume-pace fade rule

*gate · NQ; MNQ · n/a · closed: did not hold out of sample · 2026-11*

![Spike filter on a fade: sell short only after a 60-second spike (one of three filters tested)](../charts/L0164.svg)

**Idea.** On a volume-pace fade rule, fade only after a tight 20-minute range, a slow 10-minute run, or a 60-second spike.

**Test.** Found on random moments 2025-26, tested as a trigger with a 2023-24 holdout.

**Result.** Holdout baseline -$2.18 a trade; range filter -$2.36; slow run -$2.17; spike -$1.25; the bad-side control -$1.41 beats the filter.

**Verdict.** All fail the holdout.

## L0165 · Detecting a 'fade day' early

*study · NQ; M2K · Daily, read at 10:30 ET · closed: no edge · 2026-11*

**Idea.** Find days on which fades work and detect them by 10:30 ET from first-hour readings (efficiency, average crossings, time beyond 2 ATR, opening range, ATR against its 20-day median, overnight range, the rule's own first hour, yesterday).

**Test.** Daily score of the plain fade rule on 311 NQ days 2025-26 and 1,115 days 2019-2024.

**Result.** After the fact, fade days have little time beyond 2 ATR and many average crossings (rank correlation -0.38 and +0.28). Early: 0 of 9 readings, rank correlations -0.07 to +0.05, no day-to-day persistence, and the first hour does not predict the rest.

**Verdict.** Fade days can be described afterwards but not detected early.

## L0166 · Fade rule after sell-off lows and in holiday sessions

*gate · MNQ · Weeks and sessions · closed: no edge · 2026-11*

*As reported, not re-verified: 91 trades*

**Idea.** Look for a repeatable condition behind a hot week of the fade rule: the rule works in the week after a sell-off low, in holiday weeks, when volatility is high, or on holiday and early-close sessions.

**Test.** Pre-registered cells on the MNQ replica of the rule 2019-05 to 2024-12 (1,425 sessions): 23 post-low episodes, 50 holiday weeks, and a late-registered cell of 13 holiday and early-close sessions.

**Result.** Week after a low -$1.10 against -$1.37 elsewhere (t 0.6); holiday weeks -$1.11 against -$1.49 (t 0.9), Thanksgiving weeks the worst at -$4.07. Holiday and early-close sessions made +$1.47 plus or minus 1.46 on 91 trades (t 2.0), almost all from the half-day Friday after Thanksgiving (43 of 50 wins over six years). The 20 sessions after 16 earlier hot stretches averaged -$1.44.

**Verdict.** Neither judged alternative is supported; the half-day Friday is only a lean to tag forward, and hot weeks are followed by the ordinary losing rate.

## L0167 · Fades taken inside a trend leg

*gate · NQ; MES; M2K · 30-min leg · closed: no edge · 2026-11*

![Trend-leg gate: skip a fade when price has already run 4 ATR or more against it in 30 minutes](../charts/L0167.svg)

**Idea.** Skip fades when price has already moved 4 ATR or more against the fade over the prior 30 minutes.

**Test.** Mechanical candle-turn fades bucketed by the prior 30-minute move on NQ 2025-26 and 2019-2024, MES and M2K.

**Result.** Leg of 4 or more minus under 2: -$0.16 on NQ 2025-26 and -$0.31 on 2019-2024, both inside their margins; MES +$1.86. The stop rate (27 to 32 %) and the average loss were the same in every bucket.

**Verdict.** Mechanically not worse and not riskier.

## L0168 · Good fade periods, day stops, indicators as fade filters

*gate · NQ; MES; M2K · Half hours, day so far, 1/5/15-min indicators · closed: did not hold out of sample · 2026-11*

**Idea.** Take or skip mechanical fades according to recent results (a good half hour predicts the next, the day so far), stop rules (after 2 to 4 losers, day up or down a set amount, a clock), or 18 bar indicators such as trend slope, Laguerre RSI, Choppiness, ADX and a volume oscillator.

**Test.** Plain fade rule on NQ 2025-01 to 2026-09 (8,991 trades) for discovery, confirmed on NQ 2019-24 (34,416 trades), MES and M2K; 38 gaps read with a pre-stated two-standard-error bar.

**Result.** 3 candidates against about 2 expected by chance, 0 confirmed, and all three had the opposite sign on NQ 2019-24. Half hour to next half hour rank correlation was +0.014; the trades a stop rule would skip were no worse than the rest.

**Verdict.** Nothing confirmed; a daily stop is a risk-control choice, not an edge.

## L0169 · Quiet-day forecast and trades built on it

*gate · NQ; ES; SPY · Daily, calls at 09:29 and 10:30 · closed: no edge · 2026-11*

**Idea.** Forecast quiet days at 09:29 or 10:30 and then fade the first-hour range, gate a channel fade, or stop trend rules entering after 10:30.

**Test.** Rules discovered on 2018-22, frozen, judged on 2023-26 with placebos.

**Result.** Quiet days are forecastable (AUC 0.79 and 0.86 at 10:30) but the first-hour fade and the channel-fade gate fail (16 and 17 of 20). Blocking trend entries after 10:30 on forecast-quiet days: +$860 and -$1,008 by period, placebo 78 and 90 of 100.

**Verdict.** The forecast works; no trade built on it does. Forecast-quiet days that break out give the savings back.

## L0170 · Real-time day-type gate on the mechanical stack

*gate · MNQ; NQ · 60-bar and session-so-far features · closed: no edge · 2026-11*

**Idea.** Gate a mechanical entry stack by day type measured in real time: session range in ATRs and the share of time price spends 1 to 2 ATR from its average (rotational versus wide day).

**Test.** Mechanical stack rules scored by terciles of the day-type features, cuts fixed on 2023-24 and checked on 2025-26.

**Result.** Every tercile lost $1 to $2.6 a trade per MNQ in both 2023-24 and 2025-26.

**Verdict.** Day type does not create an automatable edge.

## L0171 · Slope of the 2 ATR band as a fade filter (mechanical)

*gate · NQ; MES; M2K · 1-min, 5-bar change · closed: did not hold out of sample · 2026-11*

![Band-slope filter: skip a fade when the stretched-side band is curling back toward the mean](../charts/L0171.svg)

**Idea.** Skip fades when the stretched-side band is curling back toward the mean (or, in reverse, take only those).

**Test.** One cut picked on NQ 2025-01 to 2026-09 at the candle-turn entry, then confirmed on NQ 2019-2024, MES and M2K.

**Result.** The best of 8 cuts had a gap of +$1.92 (twice the standard error 2.52) and its takes still lost -$0.59. Out of sample the sign reversed: positive in 1 of 6 years on NQ 2019-2024, and negative gaps on MES and M2K.

**Verdict.** Does not help.

## L0172 · Variance-ratio switch between fade and trend strategies

*gate · NQ; ES · Daily · closed: no edge · 2026-11*

**Idea.** Run the fade strategies on days when the variance ratio of recent sessions says mean-reverting and the trend strategies when it says trending.

**Test.** Pre-registered with shifted-regime placebos.

**Result.** The switch loses $389k and $268k against always-on and beats 1 of 20 and 15 of 20 shifted placebos. After the fact, a low ratio was good for both fade and trend strategies in 2023-26 and the opposite for fades in 2020-22.

**Verdict.** Fails; recorded only.

## L0173 · QQQ relative volume over 1 as a gate on a volume-pace fade rule

*gate · MNQ; NQ; QQQ · 1-min · closed: no edge · 2026-12 · replay engine*

![Volume gate: take the fade only when QQQ's session volume is running above its 20-session average](../charts/L0173.svg)

**Idea.** Take the fade entries only when QQQ's cumulative session volume is above its 20-session average for that time of day.

**Test.** Pre-stated: a mechanical copy of the fade rule 2025-01 to 2026-11 (4,822 trades), three replay-engine variants, and the fade rule on MNQ ticks 2019-24 (21,046 trades).

**Result.** Mechanical copy: over 1 -$0.92 against -$0.23 per MNQ, difference -$0.70 plus or minus 1.22. Replay-engine variants -$12.00, -$0.75 and +$4.25 per NQ contract, all inside the margin. 2019-24 +$0.15 plus or minus 0.30 with both sides losing every year.

**Verdict.** Third null for relative volume; the positive rank correlation is payoff scale, not edge.

## L0174 · Real-time follow-through (trendiness) filter for fades

*gate · NQ; MNQ · Trailing 3 to 60 minutes of 1-min bars · closed: did not hold out of sample · 2026-12*

![Follow-through filter: skip a fade when the trailing hour has been trending](../charts/L0174.svg)

**Idea.** Skip fades when the last hour or last few minutes show follow-through: positive 1-minute return autocorrelation, few crosses of the 21-bar average, many bars 2 ATR or more out, a strong 10-minute run, or low bar-to-bar overlap (stepping bars).

**Test.** Pre-stated tests on a replica of the fade rule 2025-26 (5,006 trades) and out of sample on 2019-24 (about 20,000 trades), plus persistence checks over about 1,900 days.

**Result.** No reading reached two standard errors in 2025-26 and the crosses reading was reversed on 2019-24 (+$1.34 plus or minus 0.36 the other way). The readings do not persist from one hour to the next (rank correlations -0.05 to +0.10, against +0.86 to +0.92 for ATR). A low-overlap skip against the 60-minute move cut the back-test loss (2019-24 -$1.47 to -$1.05 per MNQ) but never made the rule positive.

**Verdict.** A trend day is a bad fade day only in hindsight; trailing trendiness is measurable but not persistent and is not a filter.

## L0175 · Take a fade only when another bot agrees

*gate · NQ; MNQ · n/a · closed: data or code error · 2026-12*

**Idea.** Gate one fade bot on another: take a fade signal only when a second bot (or several other rules) is also in on the same side.

**Test.** Entry matching between the fade bots and other rules run on a simulated account over 2025-26, first with a two-sided 60-second match window, then using only what was known at the entry second; a four-rule agreement count on 24,000 entries.

**Result.** The two-sided match passed its bar (+$6.85 a micro, t 5.2) but is hindsight: the later bot only enters when the move is working. Knowable at the signal, the gap is +$0.70 (t 0.4). The agreement count gave +0.64 points (t 2.12) pooled, but +0.55 (t 1.3) once each rule's own average is removed.

**Verdict.** Not usable; do not gate one bot on another's entry.
