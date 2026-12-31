# Signed tape flow

31 rejected ideas. Columns and units are explained in the README.

## L0209 · Futures-native flow state and trend-state signals

*study · NQ; ES · 3-min and 5-min · closed: did not hold out of sample · 2026-07 · early quick simulation*

**Idea.** Compute the same signed tape flow oscillator on futures ticks and trade its cycle state, the chart trend state, or the two agreeing.

**Test.** A frozen battery fitted on one NQ contract (66 sessions) and run out of sample on an ES contract (19 overlapping sessions).

**Result.** The 3-minute flow state went from profit factor 1.04 on NQ shorts to 0.64 on ES shorts (spread t -0.53); the cells that replicated were pure long beta. Futures-native flow correlates only 0.02 with the real SPY flow lines.

**Verdict.** Naked flow or trend state signals on futures are null.

## L0210 · Aggressor-side signed SPY flow rebuild

*study · SPY; ES · 5-min flow bars · closed: no edge · 2026-08*

**Idea.** Rebuild the 5-year SPY signed tape flow series using the exchange-reported aggressor side of each trade instead of the tick rule, and test whether flow crosses and flow states built that way track a reference flow indicator better or predict price; also tested quote-rule signing and venue subsets.

**Test.** 538 million SPY trades on 6 lit venues, 2021-08 to 2026-07 (1,253 sessions), scored against 41 sessions of the recorded indicator and against forward ES and SPY returns.

**Result.** Aggressor signing raised raw correlation with the indicator (0.42 versus 0.38) but made cross timing worse (57.5% versus 61.2% within one bar). Bullish crosses showed a drift-adjusted 60-minute excess of +$17.7 per ES contract (t 2.38, positive in all 6 years), about equal to the round-trip cost; a three-venue subset held out at +$33.6 (t 2.02). The final 1,253-session state clock test was null (spreads -0.07 to +0.07 basis points a bar, |t| at most 1.8).

**Verdict.** Closed on both fidelity and the state clock: reported-side signing is not the missing ingredient and no real-time venue data licences are to be bought.

## L0211 · Anticipating the flow cross (fire early)

*entry · NQ · 5-min · closed: no edge · 2026-08*

![Early flow entry: buy while the tape-flow lines are closing in, before they cross](../charts/L0211.svg)

**Idea.** Enter before the fast flow line and the slow flow line cross, when the spread is narrowing and small, or smooth the lines so the cross fires sooner.

**Test.** Event study on the flow bars in the August 2026 sweep.

**Result.** The cross is three times more predictable than its base rate (47.6 % against 15.7 %) but early entry is worse: -$93.7 a trade against entering at the cross, with a 52 % false-start rate; all early fires -$18.9 a trade against +$169.4 for cross-only. Speeding up the fast line gives fewer crosses, because the slow average is the lever.

**Verdict.** Closed; earlier is the wrong direction.

## L0212 · Classic flow divergence (price lower low, flow higher low)

*study · ES; NQ · 5-min · closed: did not hold out of sample · 2026-08*

![Flow divergence: buy when price makes a lower low while the tape-flow oscillator makes a higher low](../charts/L0212.svg)

**Idea.** Buy when price makes a lower low while the signed tape flow oscillator makes a higher low.

**Test.** 43 days of the recorded flow feed, then the five-year reconstruction of the flow series split into train and holdout.

**Result.** t +1.69 (ES) and +1.44 (NQ) on the 43 recorded days, but negative in all four reconstruction cells.

**Verdict.** The short-sample positive was noise.

## L0213 · Close-bar tape flow as an overnight predictor

*study · SPY · 5-min bars, next open / next day · closed: no edge · 2026-08*

**Idea.** A signed dollar-flow oscillator on SPY (signed tape flow) prints its largest bar at the close, and that bar runs against the last 5 minutes of price. Test whether that contrarian close bar predicts the next open or next day.

**Test.** 41 to 48 recorded sessions of a third-party flow feed against reconstructed tape flow and closing-auction imbalance data.

**Result.** Close-bar flow correlated -0.48 with the last-5-minute price move, but its forecast of the next open (t -0.14) and next day (t -0.32) was nil. The published closing-auction imbalance did not explain the bar (correlation +0.05 to -0.17).

**Verdict.** The contrarian close bar is mechanical, not informational; nothing to trade.

## L0214 · Counter-flow trades (fading mature flow states and crosses)

*study · ES; NQ · 5-min, 15-60 min horizon · closed: one market regime only · 2026-08 · bar or data study*

**Idea.** Trade against the signed tape flow oscillator: fade a state once it is old, fade flow crosses, or short inside mature bull states.

**Test.** Five-year reconstructed SPY signed tape flow against ES and NQ minute bars, 1,255 sessions, pre-registered arms, in-sample / out-of-sample split at 2024-01-30.

**Result.** The state-age effect went from +$35 a bar on ES (t +5.4) in sample to -$8 out of sample, and NQ from +$47 to -$34 (t -2.2). The mature-state fade lost in sample and was about zero out of sample; cross fades were about zero.

**Verdict.** The flow-versus-price relationship flips by era (momentum 2021-23, mean-reverting 2024-26); nothing is stable enough to trade either way.

## L0215 · Disagree: trade the flow when it opposes the price trend

*entry · ES; NQ; SPY; QQQ; YM; RTY · 5-min · retracted: one market regime only · 2026-08 · replay engine*

![Flow against trend: buy when tape flow turns up while the price trend is still down, exit when they agree](../charts/L0215.svg)

**Idea.** Disagree: enter in the direction of the SPY or QQQ tape-flow oscillator only while it disagrees with ZenTrend (my open-source trend indicator), and exit as soon as they agree.

**ZenTrend.** It compares how fast a short and a longer regression line are moving. The script is open source. [How it is calculated](../zentrend.md)

**Test.** Discovered on 42 sessions of June and July 2026, then a five-year back-test, platform replays on four windows, a causal grid on four indices and a 122-window run of the replay engine.

**Result.** Discovery: +2.63 basis points on ES and +3.75 on NQ over 15 minutes on disagreement bars and negative when the two agree. Five years: ES -$208.8k and NQ -$112.3k, negative every year 2021 to 2025, about flat before costs. Replays printed +$20.6 to +$123.1 a trade, but the replay read the flow five minutes early. Full-history replay-engine run with QQQ flow: best cell -$4.96 a contract in 3 of 9 years. On YM and RTY it makes -$6 to -$13 a trade.

**Verdict.** A recent-regime effect: positive only in the 2026 period it was found in. Confirmation variants, a rescue sweep of filters and Laguerre RSI as the price leg did not change that.

**Replay runs.** Every replay-engine run tied to this idea, computed for this edition: one contract a trade, after $3.98 a round trip, whole trade list. "Windows" is the number of contract periods in the list. See the README for the definitions. The viewer (`index.html`) shows a board and an equity curve for each row.

| Run | Market | Windows | Trades | Wins | Net P&L | $ a trade | Profit factor | Sharpe | Max drawdown | Avg win | Avg loss | Largest win | Largest loss | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Disagree entry on QQQ flow, four index futures, 122 windows | NQ | 31 | 16,457 | 47 % | -$72,349 | -$4 | 0.98 | -0.27 | -$121,010 | +$452 | -$411 | +$20,701 | -$5,264 | -0.78 |
| Disagree entry on QQQ flow, four index futures, 122 windows | ES | 31 | 18,172 | 45 % | -$203,300 | -$11 | 0.91 | -1.31 | -$222,257 | +$265 | -$234 | +$13,159 | -$3,379 | -3.76 |
| Disagree entry on QQQ flow, four index futures, 122 windows | YM | 30 | 17,612 | 46 % | -$169,376 | -$10 | 0.90 | -1.53 | -$179,688 | +$190 | -$180 | +$8,841 | -$2,609 | -4.31 |
| Disagree entry on QQQ flow, four index futures, 122 windows | RTY | 30 | 15,453 | 46 % | -$146,183 | -$9 | 0.89 | -1.68 | -$148,100 | +$169 | -$164 | +$6,406 | -$1,979 | -4.66 |
| Disagree entry on SPY flow, four index futures, 122 windows | NQ | 31 | 9,984 | 47 % | -$114,511 | -$11 | 0.96 | -0.63 | -$141,615 | +$533 | -$498 | +$10,156 | -$6,029 | -1.43 |
| Disagree entry on SPY flow, four index futures, 122 windows | ES | 31 | 11,716 | 45 % | -$147,867 | -$13 | 0.91 | -1.39 | -$161,687 | +$293 | -$265 | +$6,584 | -$3,341 | -3.19 |
| Disagree entry on SPY flow, four index futures, 122 windows | YM | 30 | 11,143 | 46 % | -$120,534 | -$11 | 0.90 | -1.70 | -$128,605 | +$205 | -$196 | +$4,746 | -$2,214 | -3.79 |
| Disagree entry on SPY flow, four index futures, 122 windows | RTY | 30 | 10,146 | 46 % | -$109,741 | -$11 | 0.88 | -1.89 | -$113,616 | +$178 | -$173 | +$3,891 | -$1,899 | -4.18 |
| Disagree on QQQ flow with a break-even arm, 5-minute | NQ | 31 | 20,474 | 54 % | -$102,897 | -$5 | 0.97 | -0.37 | -$145,992 | +$353 | -$427 | +$20,701 | -$5,264 | -1.06 |
| Disagree on QQQ flow with a break-even arm, 5-minute | ES | 31 | 20,650 | 49 % | -$225,475 | -$11 | 0.90 | -1.49 | -$241,664 | +$205 | -$220 | +$13,159 | -$3,441 | -4.26 |
| Disagree on QQQ flow with a break-even arm, 5-minute | YM | 30 | 19,850 | 52 % | -$187,513 | -$9 | 0.89 | -1.73 | -$194,959 | +$143 | -$178 | +$8,841 | -$2,609 | -4.85 |
| Disagree on QQQ flow with a break-even arm, 5-minute | RTY | 30 | 19,670 | 52 % | -$177,617 | -$9 | 0.88 | -2.05 | -$177,619 | +$125 | -$157 | +$6,406 | -$1,979 | -5.69 |
| Disagree on QQQ flow, NQ, 5-minute bars | NQ | 31 | 18,166 | 47 % | -$121,716 | -$7 | 0.97 | -0.43 | -$170,014 | +$467 | -$427 | +$20,701 | -$5,264 | -1.23 |
| Disagree on QQQ flow, stop 0.5 ATR, 5-minute bars | NQ | 31 | 31,908 | 30 % | -$232,644 | -$7 | 0.95 | -0.93 | -$275,341 | +$469 | -$211 | +$20,701 | -$2,349 | -2.66 |
| Disagree on QQQ flow, stop 0.5 ATR, 5-minute bars | ES | 31 | 33,209 | 27 % | -$402,097 | -$12 | 0.86 | -2.79 | -$406,079 | +$267 | -$118 | +$13,159 | -$2,566 | -8.11 |
| Disagree on QQQ flow, stop 0.5 ATR, 5-minute bars | YM | 30 | 31,646 | 29 % | -$274,541 | -$9 | 0.87 | -2.68 | -$277,237 | +$191 | -$92 | +$8,841 | -$1,099 | -7.62 |
| Disagree on QQQ flow, stop 0.5 ATR, 5-minute bars | RTY | 30 | 31,448 | 30 % | -$248,638 | -$8 | 0.86 | -2.98 | -$248,694 | +$166 | -$82 | +$6,406 | -$669 | -8.41 |
| Disagree on QQQ flow, stop 1.0 ATR, 5-minute bars | NQ | 31 | 23,473 | 41 % | -$123,788 | -$5 | 0.97 | -0.45 | -$169,977 | +$465 | -$337 | +$20,701 | -$4,664 | -1.30 |
| Disagree on QQQ flow, stop 1.0 ATR, 5-minute bars | ES | 31 | 23,865 | 39 % | -$242,920 | -$10 | 0.91 | -1.59 | -$253,914 | +$264 | -$184 | +$13,159 | -$2,991 | -4.57 |
| Disagree on QQQ flow, stop 1.0 ATR, 5-minute bars | YM | 30 | 23,129 | 40 % | -$196,998 | -$9 | 0.90 | -1.86 | -$204,729 | +$189 | -$143 | +$8,841 | -$2,009 | -5.26 |
| Disagree on QQQ flow, stop 1.0 ATR, 5-minute bars | RTY | 30 | 22,951 | 41 % | -$185,075 | -$8 | 0.89 | -2.11 | -$185,528 | +$165 | -$127 | +$6,406 | -$1,319 | -5.90 |
| Disagree on QQQ flow, stop 1.5 ATR, 5-minute bars | NQ | 31 | 20,388 | 45 % | -$113,579 | -$6 | 0.97 | -0.41 | -$154,881 | +$466 | -$394 | +$20,701 | -$7,004 | -1.18 |
| Disagree on QQQ flow, stop 1.5 ATR, 5-minute bars | ES | 31 | 20,597 | 43 % | -$217,801 | -$11 | 0.91 | -1.41 | -$238,261 | +$265 | -$216 | +$13,159 | -$4,441 | -4.04 |
| Disagree on QQQ flow, stop 1.5 ATR, 5-minute bars | YM | 30 | 20,013 | 44 % | -$188,817 | -$9 | 0.90 | -1.72 | -$197,445 | +$190 | -$166 | +$8,841 | -$3,004 | -4.86 |
| Disagree on QQQ flow, stop 1.5 ATR, 5-minute bars | RTY | 30 | 19,929 | 44 % | -$182,332 | -$9 | 0.89 | -2.06 | -$183,126 | +$166 | -$149 | +$6,406 | -$1,974 | -5.76 |
| Disagree on QQQ flow, stop 2.0 ATR, 5-minute bars | NQ | 31 | 19,064 | 46 % | -$111,525 | -$6 | 0.97 | -0.40 | -$160,505 | +$468 | -$415 | +$20,701 | -$4,279 | -1.15 |
| Disagree on QQQ flow, stop 2.0 ATR, 5-minute bars | ES | 31 | 19,163 | 44 % | -$203,394 | -$11 | 0.92 | -1.32 | -$223,663 | +$265 | -$226 | +$13,159 | -$2,654 | -3.80 |
| Disagree on QQQ flow, stop 2.0 ATR, 5-minute bars | YM | 30 | 18,611 | 46 % | -$165,607 | -$9 | 0.91 | -1.53 | -$175,745 | +$189 | -$174 | +$8,841 | -$1,919 | -4.31 |
| Disagree on QQQ flow, stop 2.0 ATR, 5-minute bars | RTY | 30 | 18,559 | 46 % | -$186,750 | -$10 | 0.88 | -2.06 | -$187,770 | +$165 | -$157 | +$6,406 | -$2,269 | -5.75 |
| Disagree on QQQ flow, stop 3.0 ATR, 5-minute bars | NQ | 31 | 18,166 | 47 % | -$121,716 | -$7 | 0.97 | -0.43 | -$170,014 | +$467 | -$427 | +$20,701 | -$5,264 | -1.23 |
| Disagree on QQQ flow, stop 3.0 ATR, 5-minute bars | ES | 31 | 18,172 | 45 % | -$203,300 | -$11 | 0.91 | -1.31 | -$222,257 | +$265 | -$234 | +$13,159 | -$3,379 | -3.76 |
| Disagree on QQQ flow, stop 3.0 ATR, 5-minute bars | YM | 30 | 17,612 | 46 % | -$169,376 | -$10 | 0.90 | -1.53 | -$179,688 | +$190 | -$180 | +$8,841 | -$2,609 | -4.31 |
| Disagree on QQQ flow, stop 3.0 ATR, 5-minute bars | RTY | 30 | 17,488 | 46 % | -$168,772 | -$10 | 0.89 | -1.86 | -$170,021 | +$166 | -$161 | +$6,406 | -$1,979 | -5.17 |
| Disagree on QQQ flow, stop 5.0 ATR, 5-minute bars | NQ | 31 | 17,807 | 47 % | -$118,372 | -$7 | 0.97 | -0.42 | -$172,573 | +$467 | -$428 | +$20,701 | -$6,729 | -1.20 |
| Disagree on QQQ flow, stop 5.0 ATR, 5-minute bars | ES | 31 | 17,792 | 45 % | -$196,512 | -$11 | 0.91 | -1.26 | -$217,617 | +$265 | -$234 | +$13,159 | -$3,566 | -3.61 |
| Disagree on QQQ flow, stop 5.0 ATR, 5-minute bars | YM | 30 | 17,196 | 46 % | -$161,215 | -$9 | 0.90 | -1.46 | -$171,377 | +$190 | -$181 | +$8,841 | -$2,429 | -4.11 |
| Disagree on QQQ flow, stop 5.0 ATR, 5-minute bars | RTY | 30 | 17,116 | 46 % | -$174,692 | -$10 | 0.88 | -1.89 | -$175,699 | +$165 | -$162 | +$6,406 | -$2,609 | -5.25 |
| Disagree on QQQ flow, stop at higher-timeframe VWMA | NQ | 31 | 42,063 | 46 % | -$482,171 | -$11 | 0.92 | -1.71 | -$516,913 | +$296 | -$272 | +$20,701 | -$5,924 | -4.88 |
| Disagree on QQQ flow, stop at higher-timeframe VWMA | ES | 31 | 41,899 | 42 % | -$618,996 | -$15 | 0.83 | -3.97 | -$626,807 | +$172 | -$148 | +$13,159 | -$3,716 | -11.38 |
| Disagree on QQQ flow, stop at higher-timeframe VWMA | YM | 30 | 40,764 | 44 % | -$448,276 | -$11 | 0.83 | -4.06 | -$450,266 | +$120 | -$115 | +$7,206 | -$2,609 | -11.39 |
| Disagree on QQQ flow, stop at higher-timeframe VWMA | RTY | 30 | 41,165 | 44 % | -$432,162 | -$10 | 0.82 | -4.74 | -$432,274 | +$106 | -$103 | +$6,406 | -$1,769 | -13.19 |
| Disagree on QQQ flow, stop at lower-timeframe VWMA | NQ | 31 | 38,848 | 42 % | -$430,810 | -$11 | 0.93 | -1.51 | -$469,685 | +$331 | -$257 | +$20,701 | -$5,924 | -4.35 |
| Disagree on QQQ flow, stop at lower-timeframe VWMA | ES | 31 | 39,039 | 38 % | -$568,200 | -$15 | 0.83 | -3.58 | -$577,044 | +$194 | -$140 | +$13,159 | -$3,716 | -10.40 |
| Disagree on QQQ flow, stop at lower-timeframe VWMA | YM | 30 | 38,580 | 40 % | -$420,158 | -$11 | 0.83 | -3.76 | -$423,873 | +$133 | -$108 | +$7,206 | -$2,394 | -10.71 |
| Disagree on QQQ flow, stop at lower-timeframe VWMA | RTY | 30 | 38,805 | 40 % | -$405,989 | -$10 | 0.82 | -4.36 | -$406,115 | +$119 | -$96 | +$6,406 | -$1,769 | -12.36 |
| Disagree on SPY flow, NQ, 5-minute bars | NQ | 31 | 18,209 | 47 % | -$194,222 | -$11 | 0.95 | -0.71 | -$225,625 | +$460 | -$432 | +$10,156 | -$6,029 | -2.04 |
| Disagree, NQ, stop 0.8 ATR, target 24 ATR, 5-minute | NQ | 22 | 17,632 | 38 % | -$66,935 | -$4 | 0.98 | -0.32 | -$118,099 | +$538 | -$340 | +$20,701 | -$3,749 | -0.77 |
| Disagree, NQ, stop 1.0 ATR, target 24 ATR, 5-minute | NQ | 22 | 16,090 | 41 % | -$82,868 | -$5 | 0.98 | -0.39 | -$133,475 | +$537 | -$386 | +$20,701 | -$4,664 | -0.93 |
| Disagree, NQ, stop 1.5 ATR, target 24 ATR, 5-minute | NQ | 22 | 13,956 | 45 % | -$79,960 | -$6 | 0.98 | -0.37 | -$130,506 | +$539 | -$452 | +$20,701 | -$7,004 | -0.88 |
| Disagree, NQ, stop 2.0 ATR, target 24 ATR, 5-minute | NQ | 22 | 13,069 | 46 % | -$75,035 | -$6 | 0.98 | -0.35 | -$132,800 | +$542 | -$473 | +$20,701 | -$4,279 | -0.82 |
| Disagree, NQ, stop 3.0 ATR, target 24 ATR, 5-minute | NQ | 22 | 12,465 | 47 % | -$82,266 | -$7 | 0.97 | -0.37 | -$133,759 | +$539 | -$487 | +$20,701 | -$5,264 | -0.88 |


## L0216 · False-start reversal (flow signal)

*entry · NQ; ES · Intraday · closed: costs eat the edge · 2026-08 · replay engine*

![False-start reversal: sell when a tape-flow signal fails and the flow lines cross back](../charts/L0216.svg)

**Idea.** Trade the reversal after a tape-flow signal makes a false start, with real stops; variants placed the stop at the 1-, 5- or 15-minute volume-weighted moving average.

**Test.** Replay-engine runs with causal flow, 27 ES and NQ windows over five years, 23,391 trades across variants, $5 round-trip cost, with an inverse control.

**Result.** The naive hold figure of +$77.2 a trade fell to +$4.22 gross and -$0.78 net (5,866 trades, day t +0.69). Every moving-average stop variant was worse (-$15.63 to -$18.69 net) and the inverse control also lost (-$21.75). NQ +$4.10 a trade against ES -$13.02; the earlier confirmation was one window. This is the same rule as L0220, tested in a separate campaign. Both entries show the same trade list on their boards, so count it once.

**Verdict.** No edge: the signal and its inverse both lose, so the loss is friction and stop geometry, not direction.

**Replay stats.** Computed for this edition from the replay-engine trade list kept from the original test: one contract a trade, after $3.98 a round trip. See the README for the definitions.

| Board | Window | Trades | Wins | Net P&L | $ a trade | Profit factor | Sharpe | Max drawdown | Avg win | Avg loss | Largest win | Largest loss | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NQ | whole list | 4,426 | 49 % | +$28,045 | +$6 | 1.02 | 0.20 | -$52,860 | +$703 | -$665 | +$7,791 | -$5,539 | +0.45 |
| NQ | 2023 on | 3,478 | 49 % | +$21,538 | +$6 | 1.02 | 0.20 | -$51,415 | +$691 | -$660 | +$7,791 | -$5,539 | +0.38 |
| ES | whole list | 1,763 | 47 % | -$15,504 | -$9 | 0.96 | -0.45 | -$27,246 | +$427 | -$395 | +$4,109 | -$3,579 | -0.64 |
| ES | 2023 on | 1,763 | 47 % | -$15,504 | -$9 | 0.96 | -0.45 | -$27,246 | +$427 | -$395 | +$4,109 | -$3,579 | -0.64 |

![NQ: equity curve, one point a month](../charts/L0216-eq1.svg) ![ES: equity curve, one point a month](../charts/L0216-eq2.svg)


## L0217 · Fast flow line slope, alone and multi-timeframe

*study · ES; NQ · 5/15/30-min · closed: no edge · 2026-08*

**Idea.** Use the direction of the fast flow line of the signed tape flow oscillator (rising or falling), alone or agreeing across 5, 15 and 30 minutes, to predict the next 5 to 60 minutes.

**Test.** Real indicator values for 54 symbols over 42 days, drift-neutral spread, clustered by day.

**Result.** Slope t between -1.61 and +1.05 across horizons with about half the symbols on each side; multi-timeframe agreement t +0.63 and +0.82. Slope is independent of price momentum (correlation +0.156) but predicts nothing.

**Verdict.** No predictive edge in the slope; combining it with the trend filters fails for lack of signal.

## L0218 · Flow Capitulate (contrarian hold until the flow cross)

*entry · NQ · 5-min · closed: no edge · 2026-08*

![Contrarian flow hold: buy against a bearish flow state and hold until the flow lines cross back](../charts/L0218.svg)

**Idea.** Hold a contrarian position against the flow state and wait for the flow lines to cross back before exiting.

**Test.** Run on three identical NQ replay windows beside Disagree as matched pairs (173 shared days).

**Result.** Lost $174.8 to $358.8 a trade in each window (-$235.9 overall), with 14 to 17% of trades hitting the disaster stop at -$1,026 to -$1,881; Disagree beat it on 136 of 173 shared days.

**Verdict.** No edge; the cross often arrives only after the disaster stop.

## L0219 · Flow Capitulate (contrarian long on a bear cross)

*entry · NQ · 5-min · closed: no edge · 2026-08*

*As reported, not re-verified: 1,117 trades · 41.1 % wins*

![Flow capitulation: buy when the tape-flow lines cross down in an already weak market, sell at the next cross up](../charts/L0219.svg)

**Idea.** Buy NQ when the primary signed tape flow oscillator makes a bearish flow cross while the context feed is already bearish (a capitulation), and exit at the next bullish flow cross.

**Test.** Platform replay, five NQ windows from 2021 to 2025, 1,117 trades over 292 trading days.

**Result.** -$235.9 a trade, 41.1 % wins, profit factor 0.45, day-t -9.45. It lost -$178.8 a trade while NQ rose 15.6 % and -$176.2 while NQ rose 8.0 %.

**Verdict.** No edge: a long-only rule that loses in rallies has entries worse than random.

## L0220 · Flow false-start reversal

*entry · NQ; ES · 5-min flow, 6-bar hold · closed: did not hold out of sample · 2026-08 · replay engine*

*As reported, not re-verified: 6,224 trades*

![Flow false start: buy when the flow lines narrow toward a cross up that does not arrive, hold six bars](../charts/L0220.svg)

**Idea.** When the fast and slow flow lines are narrowing and a cross looks likely but does not happen on the next bar, enter in the direction of the cross that failed to arrive and hold six bars, with a 3 ATR disaster stop.

**Test.** In the replay engine with real stops and fills: 3 NQ windows, then 4 untouched windows, then all 27 ES and NQ contract windows over 5 years (6,224 trades); a grid of 7 secondary stops and a mirror-trade check.

**Result.** A naive hold scored +$77.2 a trade, the replay engine +$19.4 in sample and +$37.3 on four untouched windows, but over all 27 windows it made -$0.6 a trade (NQ +$3.1, ES -$9.8): one window (+$155.8 a trade) had carried the result. All 7 secondary stops were worse because they pre-empted the time exit that earned the profit, and the mirror trade lost $19.7 a trade out of sample. This is the same rule as L0216, tested in a separate campaign. Both entries show the same trade list on their boards, so count it once.

**Verdict.** Closed; it fails cross-instrument replication.

**Replay stats.** Computed for this edition from the replay-engine trade list kept from the original test: one contract a trade, after $3.98 a round trip. See the README for the definitions.

| Board | Window | Trades | Wins | Net P&L | $ a trade | Profit factor | Sharpe | Max drawdown | Avg win | Avg loss | Largest win | Largest loss | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NQ | whole list | 4,426 | 49 % | +$28,045 | +$6 | 1.02 | 0.20 | -$52,860 | +$703 | -$665 | +$7,791 | -$5,539 | +0.45 |
| NQ | 2023 on | 3,478 | 49 % | +$21,538 | +$6 | 1.02 | 0.20 | -$51,415 | +$691 | -$660 | +$7,791 | -$5,539 | +0.38 |
| ES | whole list | 1,763 | 47 % | -$15,504 | -$9 | 0.96 | -0.45 | -$27,246 | +$427 | -$395 | +$4,109 | -$3,579 | -0.64 |
| ES | 2023 on | 1,763 | 47 % | -$15,504 | -$9 | 0.96 | -0.45 | -$27,246 | +$427 | -$395 | +$4,109 | -$3,579 | -0.64 |

![NQ: equity curve, one point a month](../charts/L0220-eq1.svg) ![ES: equity curve, one point a month](../charts/L0220-eq2.svg)


## L0221 · Flow-cycle timing on reconstructed SPY flow, five years

*entry · ES; NQ · 5-min · closed: no edge · 2026-08*

![Flow cycle: be long while the fast tape-flow line is above the slow one, out when it crosses back](../charts/L0221.svg)

**Idea.** Be long ES or NQ while the reconstructed SPY signed tape flow lines are in a bull cycle and out (or short) in a bear cycle, as the original indicator's vendor teaches.

**Test.** Pre-registered train and holdout split over 1,253 sessions (2021-08 to 2026-07) on a reconstruction of the flow; later repeated with a full-recipe reconstruction.

**Result.** Bull cycles underperformed bear cycles in both periods and both symbols (ES t -1.19 train and -0.97 holdout; NQ -1.29 and -0.84), and cycle-long trading trailed buy-and-hold in every cell. Full-recipe reconstructed bull crosses made +$9.1 a cross on ES with t about 1.1. The reconstruction agrees with the vendor's cycle states only about 70 % of the time.

**Verdict.** No timing value in the reconstructed flow as implemented here; reconstruction-based cycle rules are closed.

## L0222 · Flow-vs-price divergence band as a direction signal

*study · SPY · 5-min, 15 to 30 minute forward · closed: no edge · 2026-08 · bar or data study*

**Idea.** Read a green or red band on a chart display, the gap between the cumulative signed tape flow z-score and the cumulative price z-score since the open, as a sign that price is about to catch up with flow.

**Test.** 95,213 non-auction 5-minute bars over 1,253 sessions of a 5-year rebuilt flow history, quintiles of the gap against forward returns and ranges.

**Result.** Correlation of the gap with the forward return was +0.0008 (15 minutes); the hit rate fell from 50.3% in the most-red quintile to 47.8% in the most-green. The apparent signal in day-demeaned returns was a demeaning artifact. The band does predict range: 15-minute range 13.0 basis points in the greenest quintile against 8.5 in the reddest.

**Verdict.** A variance dial, not a direction signal; display only.

## L0223 · Follow every flow cross (long bull cross, flat bear cross)

*entry · ES; NQ; SPY · 5-min · closed: costs eat the edge · 2026-08*

*As reported, not re-verified: 7,879 trades*

![Flow cross follower: buy when the tape-flow lines cross up, exit at the next cross down](../charts/L0223.svg)

**Idea.** Be long from each bullish cross of the tape-flow oscillator to the next bearish cross.

**Test.** Five-year back-test of 7,879 trades with a 3 ATR stop, plus a study of 16,692 SPY crosses by the level at which they happen.

**Result.** +$9.2 a trade gross and -$57.5k net, positive only in 2026. Crosses with no other condition are a coin flip: about 13.3 a day, 45 % pan out from cross to cross. Crosses from deep extremes are worse than crosses near zero.

**Verdict.** Smaller than trading costs; the extreme reversal cross is one to avoid rather than a signal.

**Replay runs.** Every replay-engine run tied to this idea, computed for this edition: one contract a trade, after $3.98 a round trip, whole trade list. "Windows" is the number of contract periods in the list. See the README for the definitions. The viewer (`index.html`) shows a board and an equity curve for each row.

| Run | Market | Windows | Trades | Wins | Net P&L | $ a trade | Profit factor | Sharpe | Max drawdown | Avg win | Avg loss | Largest win | Largest loss | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Long at each flow bull cross, flat at bear cross | NQ | 31 | 8,264 | 45 % | -$55,141 | -$7 | 0.98 | -0.30 | -$98,336 | +$624 | -$526 | +$14,291 | -$5,034 | -0.69 |
| Long at each flow bull cross, flat at bear cross | ES | 31 | 8,268 | 44 % | -$59,969 | -$7 | 0.95 | -0.61 | -$77,102 | +$340 | -$276 | +$9,034 | -$3,229 | -1.40 |
| Long at each flow bull cross, flat at bear cross | YM | 30 | 7,869 | 43 % | -$56,454 | -$7 | 0.93 | -0.89 | -$56,627 | +$237 | -$195 | +$5,901 | -$2,149 | -1.99 |
| Long at each flow bull cross, flat at bear cross | RTY | 30 | 7,947 | 44 % | -$73,599 | -$9 | 0.90 | -1.43 | -$80,222 | +$195 | -$169 | +$4,081 | -$1,744 | -3.20 |


## L0224 · Futures-native signed flow cycle

*study · ES; NQ · 1-min, 5 to 60 min horizons · closed: no edge · 2026-08*

**Idea.** Build the two-line flow indicator from ES and NQ futures' own signed volume instead of SPY tape and use its bull or bear cycle state for direction.

**Test.** About 112 trading days across two symbols and two periods; forward return in bull cycles minus bear cycles at four horizons, with the prior stated in advance.

**Result.** ES and NQ have opposite signs at every horizon with any size (30 minutes: ES t -1.88, NQ t +1.54), the halves are unstable, and the largest spread is about 0.9 NQ points.

**Verdict.** Null; the futures-native branch of the flow work is closed and the indicator is only a chart tool.

## L0225 · One-bar entry lag as the cause of the flow rules' forward gap

*study · NQ · 5-min · closed: no edge · 2026-08*

*As reported, not re-verified: 348 trades*

**Idea.** Forward entries of the signed-tape-flow rules landed a median five minutes behind the simulation; test whether that delay explains the forward losses.

**Test.** Delayed the flow feed by one and two bars and re-ran the real strategy with real stops (Disagree, NQ, 43 sessions, about 348 trades).

**Result.** No delay +$121.0 a trade, one bar late +$126.2, two bars late +$115.7. A stopless check gave a cost of $2.7 for one bar.

**Verdict.** The bar-close gates were fixed as hygiene, but latency does not explain the forward loss.

## L0226 · QLead: QQQ flow leading with SPY context, long only

*entry · NQ; QQQ; SPY · 5-min · retracted: data or code error · 2026-08*

![Flow lead: buy NQ when QQQ tape flow turns bullish before SPY tape flow](../charts/L0226.svg)

**Idea.** Go long NQ when QQQ signed tape flow turns bullish first while SPY flow provides the context (a two-feed flow entry).

**Test.** 7 platform replay windows (1,152 trades), later a clean five-year causal simulation (4,311 trades) and a nine-year flow history.

**Result.** The replay showed +$212.0 a trade, 7 of 7 windows. The causal simulation gives +$1.02 gross and -$3.98 net a trade; on nine years of flow history the rule goes from +$14.54 to -$4.07 a contract (3 of 9 years).

**Verdict.** The replay result was a 5-minute flow look-ahead; QLead has no edge.

## L0227 · Recent bullish flow cross as a filter on bot entries

*gate · ES; NQ · 5-min · closed: no edge · 2026-08*

*As reported, not re-verified: 15,145 trades*

![Cross-recency filter: take a bot's long entry only within three bars of a bullish flow cross](../charts/L0227.svg)

**Idea.** Only take (or hold longer) the bots' existing long entries when signed tape flow made a bullish flow cross within the last three bars.

**Test.** First on 3,080 entries on a simulated account over 48 sessions, then on 15,145 trades over 419 sessions (2023-02 to 2026-07) using a five-year reconstruction of the flow series.

**Result.** The small sample showed a hold-time gradient (+$353 a contract for long holds). At scale fresh-cross longs made -$13.9 a contract against -$12.2 for stale ones, every clustered |t| was 1.4 or less, and the hold-time gradient inverted.

**Verdict.** Cross recency does not improve the bots' trades; the earlier gradient was noise.

## L0228 · Reconstructed tape-flow 15-minute bull cross, long ES

*entry · ES · 15-min signal, 60-min hold · closed: depends on a few outlier days · 2026-08*

*As reported, not re-verified: 1,981 trades · 52.1 % wins*

![Flow bull cross: buy when the reconstructed tape-flow lines cross up, hold 60 minutes](../charts/L0228.svg)

**Idea.** Buy one ES for 60 minutes when the reconstructed (not the vendor's) tape-flow oscillator crosses bullish on a 15-minute chart.

**Test.** Five years, 1,053 sessions, 1,981 trades, $17.66 round turn.

**Result.** Net +$27.0 a trade, 52.1 % wins, but maximum drawdown -$19,236. 2025 alone was 76 % of the profit, 2023 and 2024 were negative, and dropping the 10 best trades left +$0.5 a trade. Per-session t 1.46.

**Verdict.** Not tradable: one year and ten trades carry it.

## L0229 · SPY flow cycle as a clock for ES / NQ (long in bull cycles)

*entry · ES; NQ; SPY; QQQ · 5-min · closed: no edge · 2026-08*

![Flow-cycle clock: hold ES or NQ long only while the SPY flow cycle is bullish](../charts/L0229.svg)

**Idea.** Be long ES or NQ only while the SPY signed tape flow oscillator is in a bullish cycle, and flat (or short) in bearish cycles.

**Test.** 43 sessions of the original flow feed, then a five-year reconstruction (1,253 sessions, train 2021-24 and holdout 2025-26) and a rebuild from the full 538-million-trade tape.

**Result.** On the 43 original-feed sessions the drift-neutral spread was t 1.45 (ES) and 1.60 (NQ), but the QQQ clock failed to replicate (profit factor 0.89 to 0.92) and the 15-minute clock was null. Over five years bull cycles underperformed bear cycles on both symbols in both periods (t -0.84 to -1.29), and SPY hit rates were 49.2 to 49.9 %. Including after-hours flow destroyed the clock.

**Verdict.** The flow-cycle timing idea does not replicate on long samples; the short original-feed positive stays unproven.

## L0230 · Tape flow as an entry filter on a book of automated rules

*gate · NQ; ES; SPY; QQQ · 5-min · closed: no edge · 2026-08*

*As reported, not re-verified: 11,649 trades*

**Idea.** Skip or keep the rules' entries by the tape-flow state at entry: flow aligned with the trade, last-3-bar flow sign, or the state of a third-party flow feed.

**Test.** 8 gates by 62 strategy legs with a holdout; a 48-session re-test on 2,117 recent trades of the same book; 11,649 trades of deep history; 47 cells on the third-party feed with a permutation null.

**Result.** The first holdout failed (every uplift t under 1.0). The re-test's one stable cell, longs taken while the last three bars of flow are net negative, made -$132.7 a trade, but flow-up wins for both directions (a market-state signature) and on deep history the effect inverts in all four years. Third-party feed: uplift exactly $0.0 a contract, permutation p 0.752.

**Verdict.** Short-horizon momentum re-expressed as flow, and underpowered by about an order of magnitude per strategy; log, do not gate.

## L0231 · Venue-D dark-sweep flow leg as its own predictor

*study · SPY · 5-min · closed: no edge · 2026-08*

**Idea.** Split SPY signed tape flow into legs (lit, dark, venue-D sweeps) and test whether one leg predicts the next 5 to 30 minutes better than the blend.

**Test.** 1,212 days, train to 2024 and test from 2025.

**Result.** The venue-D leg flips sign between train (t -1.6 to -3.2) and test (t +1.6 to +3.0), as do the composite and the agree / disagree states; hit rates 49 to 51 %, sizes 0.1 to 0.5 basis points a bar.

**Verdict.** A market-wide regime flip, not a leg edge; flow level has no stable direction in any leg.

## L0232 · 'Flow leads price' long entry

*entry · ES; NQ; SPY; QQQ · 5-min flow, about 30-minute holds · closed: no edge · 2026-09*

*As reported, not re-verified: 1,350 trades*

![Flow leads price: buy the index future when ETF flow is strongly positive and price has not moved yet](../charts/L0232.svg)

**Idea.** Go long the index future when the ETF's signed tape flow z-score is strongly positive while its price z-score is still flat, on the idea that flow leads price; exit when the flow leg turns negative.

**Test.** Pre-registered spec run verbatim on the replay engine with random-long, hour-matched and confirmation control arms; about 1,200 to 1,350 trades per cell.

**Result.** ES from SPY flow -$7.99 a contract (n 1,347), NQ from QQQ flow +$17.03 (n 1,184, t 0.42, 3 of 6 years), NQ from SPY flow -$15.92; an hour-matched random long equalled the lead arm. The only residue, flow leading against falling momentum on NQ, was +$61.6 a contract (t 1.0) and mostly a dip-buy baseline.

**Verdict.** Null by its own kill criteria; the reading stays a display only.

## L0233 · Flow leads price: long on bullish flow with flat price

*entry · NQ; ES; SPY; QQQ · 5-min · closed: no edge · 2026-09*

![Flow leads price: buy when tape flow turns clearly bullish while price is still flat](../charts/L0233.svg)

**Idea.** Go long when the flow leg (signed tape flow) is clearly bullish against its own norm while price has not moved yet (buying not yet rewarded).

**Test.** Causal replay over five years on all four flow-to-future pairs, with bracket-matched and hour-matched random-long controls and a confirmation arm.

**Result.** NQ from QQQ flow +$20.25 a contract against +$18.80 for an hour-matched random long; ES from SPY flow -$10.9 with the confirmation arm at +$15.6. Every kill criterion fired.

**Verdict.** It is NQ drift; the delta reading is for display only.

## L0234 · QQQ flow 2-min and 5-min alignment scalp

*entry · NQ; QQQ · 2-min and 5-min flow, scalp exits · closed: no edge · 2026-09*

![Flow alignment scalp: buy NQ when the 2-minute and 5-minute QQQ flow point the same way](../charts/L0234.svg)

**Idea.** Take a quick NQ scalp when the QQQ signed tape flow states on the 2-minute and 5-minute series line up.

**Test.** Pre-registered on a 2-minute flow series derived for 2018-10 to 2026-08, 8 cells with the plain 5-minute flow cross as the reference trigger.

**Result.** 0 of 8 cells passed; all scalps lost 0.5 to 1.9 ticks a side with 0 of 4 confirmation years, and alignment was no better than the plain 5-minute flow cross. Excess over a coin-flip direction was about zero after 2023.

**Verdict.** Null; the 2-minute leg adds nothing and flow direction carries no forward information for NQ after 2023.

## L0235 · Flow Disagree (flow against the chart trend)

*entry · NQ; ES · 5-min · retracted: data or code error · 2026-10*

**Idea.** Enter NQ when the signed tape flow oscillator and the chart trend state disagree, and exit when they agree again; a 3 ATR disaster stop sits behind it.

**Test.** 16-window replay matrix, then a causal five-year batch of replay runs (about 15,000 trades), a 62-session run on the captured QQQ flow feed, and a forward test on a simulated account from 09-08 to 10-20 (262 trades).

**Result.** The matrix showed +$128 a trade but used flow from five minutes ahead; the causal run gave -$6.27 a trade (-$1.76 on QQQ flow). The captured-feed summer run was +$84.1 a contract. On a simulated account the forward test lost about $19,000: 7 stop-outs at 3 ATR cost $12,800 and the signal exits made -$19 a trade.

**Verdict.** Not a deployment fault; the signal has no causal edge and the forward test was to be switched off.

## L0236 · Flow Disagree (flow state against the chart)

*entry · NQ; ES; RTY · 5-min · retracted: data or code error · 2026-10*

*As reported, not re-verified: 56.5 % wins*

**Idea.** Enter when the signed tape flow state for SPY disagrees with the chart's trend, and exit when flow and chart agree again, with a 3 ATR disaster stop.

**Test.** 16-window platform replay matrix 2021 to 2025: 6,431 NQ trades over 11 windows, later 4,850 ES and 3,348 RTY trades, with matched-pair and look-ahead checks.

**Result.** The replay showed +$128.2 a trade on NQ (56.5% winners, both directions positive in all 11 windows), ES +$62.5 and RTY +$40.5, and tighter stop caps were strictly worse. The first uncontaminated batch of replay runs on 2026-08-20 put the strategy at or below breakeven net of costs, and on a simulated account the rule was negative once dirty data was removed.

**Verdict.** The replay result was superseded; the strategy does not clear costs on clean data.

## L0237 · Flow Disagree: was the bot on a simulated account worse than the replay engine?

*study · NQ; QQQ · 5-min · closed: one market regime only · 2026-10 · replay engine*

**Idea.** The Disagree rule (an NQ entry driven by 5-minute QQQ signed tape flow crosses) was losing on a simulated account, so the question was whether the bot was mis-executing the strategy, and whether trading its opposite was a real edge. The replay engine was re-run on the bot's own settings and on the flow feed the bot actually received.

**Test.** The replay engine built from the bot's source with the bot's configuration and the captured QQQ flow feed, NQ tape 2026-08-11 to 2026-10-05, compared day by day with the bot on the simulated account; judged on the clean period 2026-09-11 to 10-05 (14 days).

**Result.** Clean period: the bot -$9,488 (109 trades) against the engine -$4,925 (135 trades), daily correlation +0.89; the whole gap is four days (three days on which the bot took no trades and the day after a fix), and on the other ten days the bot was -$9,253 against the engine's -$10,720. The engine on the real feed from 08-26 to 10-05 lost $12,980 over 235 trades (-$55 a trade) and trading its opposite would have made +$7.9k after $21.70 flip costs, but the same engine made +$84 a trade over 481 trades from 06-01 to 08-25 and the inverse loses in 7 of 8 years on the 8-year history.

**Verdict.** The bot equals the engine: the six weeks were a losing stretch of a strategy with no stable sign, not a mis-wired bot and not an inverse edge.

## L0238 · Late-morning flow magnitude as a volatility or size input

*sizing · NQ; SPY; QQQ · Day · closed: no edge · 2026-10*

**Idea.** Use the absolute size of cumulative signed tape flow late in the morning to predict the afternoon's range and to size the afternoon trades of other rules up or down.

**Test.** Pre-registered on raw 1-minute flow 2021-08 to 2026-07 with within-year shuffles, applied to 8 rules' afternoon trades.

**Result.** Once the morning range is known the flow percentile adds nothing to the afternoon range (partial coefficient -0.06 in both halves). Sizing Sharpe: fixed 0.92, sized down on flow 0.70, sized up on flow 0.91, an ATR rule 1.03.

**Verdict.** Not a size input; the extra range on strong-flow days is just the morning range.

## L0239 · Big SPY buy flow on a down day, long the next day

*entry · ES; SPY · Daily · closed: depends on a few outlier days · 2026-11*

![Buying into a down day: when SPY tape flow is very strong while ES falls, buy ES for the next session](../charts/L0239.svg)

**Idea.** When SPY cumulative signed tape flow is in its top tenth of the last 250 sessions while ES falls on the day, go long ES for the next session.

**Test.** Pre-stated: holdout 2018-10 to 2021-07 (14 signals) and 2021-08 to 2026-08 (48 signals), 20 placebos.

**Result.** Holdout +74.9 basis points net, t 2.20, but without three March 2020 crash days +27.7 (t about 1.0); 2021-2026 +4.9 basis points, t 0.36.

**Verdict.** A crash-rebound effect, not a rule; signal days are logged only.
