# Inverting losers

14 rejected ideas. Columns and units are explained in the README.

## L0263 · Buy the gap-up (inverse of the gap fade)

*entry · ES · Daily session · closed: no edge · 2026-07 · early quick simulation*

*As reported, not re-verified: 112 trades*

![Gap-up buy: go long at the open on a gap-up day and hold to the close](../charts/L0263.svg)

**Idea.** Go long at the open on gap-up days and hold to the close, or go long at the exhaustion wick where the fade loses.

**Test.** ES 3-minute snapshots December 2019 to May 2026.

**Result.** Long open to close on gap-up days made +$39 a day against +$73 a day on all days and +$113 on gap-down days. Inverting the worst fade cells gave about $100 to $120 a trade on about 112 trades, negative after dropping the top 10, with an average loser of -$1,012 against a winner of +$306.

**Verdict.** Gap-up days underperform the plain long drift; buying gaps is not an edge.

## L0264 · Fading a wick scalp bot

*entry · CL; ES; YM; GC; NQ; RTY · 1-min and 2-min · closed: costs eat the edge · 2026-07 · early quick simulation*

**Idea.** Take the opposite side of the losing legs of an in-house wick scalp bot built around a volume-weighted moving average.

**Test.** Simulated-account trades: 4,257 on the 1-minute version and 2,033 on the 2-minute version.

**Result.** Crude shorts lose $41 a trade (228 trades, t -3.12) and ES longs $32 (431 trades, t -3.17), against about $30 to $34 of friction on two-minute scalps. The 2-minute version's legs flip sign against the 1-minute version, and NQ shorts are positive for the original bot.

**Verdict.** Real bleed but the capture is about the size of the costs; not worth trading.

## L0265 · Fading the volume-weighted and exponential average cross family

*entry · ES; NQ; RTY · n/a · closed: costs eat the edge · 2026-07 · early quick simulation*

*As reported, not re-verified: 82,000 trades*

![Cross fade: sell short where a volume-weighted average crosses above an exponential average, the opposite of the cross entry](../charts/L0265.svg)

**Idea.** Take the opposite side of every entry from the family that trades a cross between a volume-weighted and an exponential moving average.

**Test.** The same 82,000 trades as the cross-family test, with $15 of costs a trade.

**Result.** The fade is statistically the strongest inverse measured here yet nets about +$5 a trade against a breakeven near $20. A limit-order rescue fails because passive fills miss the fast entries where the original loses most.

**Verdict.** Real but smaller than costs.

## L0266 · Inverse of a level-based 2-minute RTY short

*entry · RTY · 2-min · closed: depends on a few outlier days · 2026-07 · early quick simulation*

**Idea.** Take the opposite side of the short leg of a level-based 2-minute rule on RTY.

**Test.** The rule's trade list with the worst trades dropped, 2026-07-07.

**Result.** Two trades of -$7,140 wrote the whole case; with the 20 worst trades dropped the leg is positive.

**Verdict.** No edge, just two accidents.

## L0267 · Inverse of a losing 1-minute Heikin-Ashi reversal rule

*entry · ES; NQ · 1-min · closed: costs eat the edge · 2026-07 · early quick simulation*

**Idea.** Because a 1-minute Heikin-Ashi reversal rule loses, trade it in the opposite direction; variants added volatility or trend filters (average true range at least 3 or 4, ADX at least 20) to the inverse.

**Test.** ES March-2026 contract back-test, 2020 to 2022 back-tests with the inverse switch (19,384 trades), the original rule's record on a simulated account from 2026-04-22 (1,961 trades) and a forward run of the inverse to 2026-07-21.

**Result.** With the old inverse logic 2020-22 lost $259,362 (profit factor 0.86). Net of costs the inverse of the wide-target short would make about +$10.7 a trade but the tight-target 1-minute rule actually run gives +$0.8, and the capped NQ inverse wins 54.1 percent yet loses $17.1 a trade. The original rule's loss of about $30 to $34 a trade in May vanished by June and July, against a cost hurdle of $35 to $60 a trade; the forward run of the inverse made -$26 a trade since May.

**Verdict.** Not viable on any symbol or direction; the inverse was stood down.

## L0268 · Inverse of an EMA bot's short side

*entry · MES; M2K; MNQ; ES; RTY · About 5-minute holds · closed: costs eat the edge · 2026-07 · early quick simulation*

**Idea.** Take the opposite side of an EMA-based bot's short trades on the micro S&P and micro Russell, which had bled persistently.

**Test.** The bot's trade records across three variants, February to July 2026 (2,171 short trades in the latest variant).

**Result.** The short side lost $16.2 a trade (t -5.29), negative every month and in all three variants, but the inverse went from +$35,000 gross to -$52,000 net at about $40 a trade of cost. Converted to full-size contracts the S&P leg was about -$2 a trade and the Russell leg about +$5.

**Verdict.** The negative edge is real but too thin to harvest by market-order inversion.

## L0269 · Fading the wick-reversal entry

*entry · NQ; YM; RTY; ES · 2-min · closed: costs eat the edge · 2026-08 · replay engine*

*As reported, not re-verified: 1,570 trades*

![Inverse of a losing entry: sell short where the wick-reversal rule would buy](../charts/L0269.svg)

**Idea.** The wick-reversal entry loses on every instrument, so take the other side.

**Test.** Sign-flip of gross results over 122 windows, then a real inverse run in the replay engine with spread measured by session.

**Result.** As it stands NQ makes -$18.93 a contract; the sign-flipped inverse makes +$10.97 (breakeven 1.10 ticks, 7 of 9 years, 1,570 trades) and ES is the worst cell at every timeframe. In the real run the inverse edge is 1.55 ticks overnight against a 3.60-tick spread, and 0.01 ticks in regular hours against 2.78. A tight loss cap helps the original and hurts the inverse by the same $6.71 a contract.

**Verdict.** Entered at market the inverse fails in every session: the only session with an edge has the widest spread.

**Replay runs.** Every replay-engine run tied to this idea, computed for this edition: one contract a trade, after $3.98 a round trip, whole trade list. "Windows" is the number of contract periods in the list. See the README for the definitions. The viewer (`index.html`) shows a board and an equity curve for each row.

| Run | Market | Windows | Trades | Wins | Net P&L | $ a trade | Profit factor | Sharpe | Max drawdown | Avg win | Avg loss | Largest win | Largest loss | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| True inverse entered at market, one NQ quarter | NQ | 1 | 52 | 44 % | +$278 | +$5 | 1.04 | 0.30 | -$1,534 | +$289 | -$219 | +$596 | -$454 | +0.15 |
| True inverse, one NQ quarter, fast-quote replay option | NQ | 1 | 52 | 44 % | +$278 | +$5 | 1.04 | 0.30 | -$1,534 | +$289 | -$219 | +$596 | -$454 | +0.15 |
| Wick-reversal entry as it stands on a 15-minute chart | NQ | 31 | 508 | 51 % | -$9,997 | -$20 | 0.89 | -0.41 | -$10,590 | +$311 | -$366 | +$811 | -$739 | -1.17 |
| Wick-reversal entry as it stands on a 15-minute chart | ES | 31 | 471 | 54 % | -$1,100 | -$2 | 0.98 | -0.08 | -$6,420 | +$194 | -$236 | +$634 | -$404 | -0.22 |
| Wick-reversal entry as it stands on a 15-minute chart | YM | 30 | 367 | 53 % | -$3,146 | -$9 | 0.89 | -0.39 | -$5,424 | +$130 | -$164 | +$246 | -$284 | -1.09 |
| Wick-reversal entry as it stands on a 15-minute chart | RTY | 30 | 685 | 54 % | -$8,386 | -$12 | 0.87 | -0.58 | -$10,488 | +$148 | -$200 | +$416 | -$454 | -1.60 |
| Wick-reversal entry as it stands on a 30-minute chart | NQ | 31 | 96 | 45 % | -$4,272 | -$45 | 0.77 | -0.40 | -$6,151 | +$331 | -$349 | +$791 | -$744 | -1.12 |
| Wick-reversal entry as it stands on a 30-minute chart | ES | 31 | 76 | 45 % | -$2,202 | -$29 | 0.78 | -0.35 | -$3,043 | +$225 | -$234 | +$634 | -$391 | -0.97 |
| Wick-reversal entry as it stands on a 30-minute chart | YM | 30 | 65 | 40 % | -$1,949 | -$30 | 0.66 | -0.54 | -$3,519 | +$148 | -$149 | +$256 | -$254 | -1.51 |
| Wick-reversal entry as it stands on a 30-minute chart | RTY | 30 | 171 | 46 % | -$4,851 | -$28 | 0.75 | -0.58 | -$5,917 | +$191 | -$212 | +$406 | -$409 | -1.61 |
| As-is entry, one NQ quarter, fast-quote replay option (base rule) | NQ | 1 | 52 | 48 % | -$1,502 | -$29 | 0.79 | -1.52 | -$3,350 | +$223 | -$262 | +$406 | -$609 | -0.76 |
| As-is entry, one NQ quarter, pair for the true inverse (base rule) | NQ | 1 | 52 | 48 % | -$1,502 | -$29 | 0.79 | -1.52 | -$3,350 | +$223 | -$262 | +$406 | -$609 | -0.76 |
| Wick-reversal entry as it stands, 2-minute chart, four symbols (base rule) | NQ | 31 | 1,565 | 48 % | -$30,764 | -$20 | 0.79 | -1.23 | -$31,479 | +$150 | -$179 | +$1,356 | -$729 | -3.53 |
| Wick-reversal entry as it stands, 2-minute chart, four symbols (base rule) | ES | 31 | 1,275 | 54 % | -$16,900 | -$13 | 0.78 | -1.20 | -$17,319 | +$89 | -$133 | +$659 | -$404 | -3.47 |
| Wick-reversal entry as it stands, 2-minute chart, four symbols (base rule) | YM | 30 | 1,335 | 54 % | -$20,583 | -$15 | 0.65 | -2.16 | -$20,583 | +$54 | -$96 | +$226 | -$284 | -6.09 |
| Wick-reversal entry as it stands, 2-minute chart, four symbols (base rule) | RTY | 30 | 1,638 | 51 % | -$21,634 | -$13 | 0.67 | -2.14 | -$21,698 | +$52 | -$82 | +$251 | -$394 | -6.04 |


## L0270 · Inverse of a 5-minute levels rule, ES short leg

*entry · ES · 5-min · closed: one market regime only · 2026-08*

*As reported, not re-verified: 121 trades*

**Idea.** Take the opposite side of a 5-minute levels rule (a control rule on a simulated account) on its ES shorts.

**Test.** De-duplicated simulated-account trades of that rule from March to July 2026.

**Result.** 121 trades at -$109 a trade and negative in all five months at first; then July turned positive (+$61.5 a trade, n 24) and the full sample slid to -$79.7 a trade, t -1.73.

**Verdict.** Downgraded to paper only once the original rule stopped losing.

## L0271 · Inverse of a level-based 3-minute rule's ES long leg

*entry · ES · 3-min · closed: one market regime only · 2026-08*

*As reported, not re-verified: 201 trades*

**Idea.** Take the opposite side of a level-based 3-minute rule's ES long entries on a simulated account, because that leg loses steadily.

**Test.** De-duplicated simulated-account trades from March to July 2026, with monthly consistency, tail-drop and friction checks.

**Result.** 201 trades at -$120 a trade, negative in all five months, still -$82 with its 20 worst dropped, t about -3.7. July strengthened to -$174 a trade on 60. Estimated net for the inverse +$60 to +$85 a trade after $34 to $59 friction.

**Verdict.** The best inverse candidate of the July scan, on five months of one regime with no out-of-sample years; it went on the short list and the inverse, run forward, did not earn (August assessment).

## L0272 · Inverting the signed tape flow book

*book · NQ; ES · 5-min · closed: depends on a few outlier days · 2026-08*

**Idea.** Take the opposite side of the flow rules (entries driven by the SPY and QQQ signed tape flow lines).

**Test.** Zero-latency five-year simulation net of $5 a round trip, plus the flow rules' recorded trade list.

**Result.** Best simulated candidate +$2.65 a trade pooled but day-clustered t -0.78. The inverse of the recorded trades was +$95.55 a trade pooled with day-t +0.64 and 95 % of it from 2 sessions; without them +$2.27 a trade. Win rates were 46 to 47 % across all ten flow strategies whatever the entry logic.

**Verdict.** The entries carry about zero directional information; inverting zero gives zero and pays the round trip again.

## L0273 · A retired level-based short rule inverted to longs at support levels

*entry · NQ; ES · 2-min · closed: did not hold out of sample · 2026-09 · replay engine*

![Inverted level rule: buy where a retired rule sold short at a support level](../charts/L0273.svg)

**Idea.** Take the short signals of a retired level-based rule on the 2-minute chart and invert them into longs, keeping only trades whose single trigger was one of five support levels (overnight low, value-area low, low-volume node, VWAP minus 1 or minus 2 standard deviations).

**Test.** An ES back-test picked the cell from about 40 level-by-side splits; one pre-registered replication on NQ, 31 contract windows 2018-10 to 2026-09 in the replay engine, $3.10 a round turn.

**Result.** The ES lead was +$6.71 a contract (n 1,358, 6 of 9 years). On NQ the same cell made +$4.04 a contract (n 1,349, t 0.50), positive in 4 of 8 years and -$4.17 without the two best years; all inverted trades together lost $4.96 a contract (t -2.8).

**Verdict.** The ES lead did not replicate on NQ, so the level-based rule stays retired on every side.

## L0274 · Invert a losing rule while another trade is on

*gate · NQ; ES · Mixed · closed: no edge · 2026-10*

**Idea.** Flip a losing fast strategy's entries, but only while a second strategy holds a trade (with or against it).

**Test.** 159 fast strategies against 141 anchors, the inverse charged a $21 to $22 flip cost, with a null census.

**Result.** Against-anchor 3 passes on both symbols versus 0 in the null; with-anchor 1 versus 0.

**Verdict.** Chance. Losing fast strategies lose their costs, not direction.

## L0275 · Stops on the inverse of a slow loser

*exit · NQ · n/a · closed: no edge · 2026-11*

![Inverse with a stop: sell when a losing rule buys, with a protective stop above](../charts/L0275.svg)

**Idea.** Take the opposite side of every trade of a losing flow-disagreement rule (the base rule) and protect that inverse position with a stop: fixed $100 to $2,000, speed-aware, or checked at time checkpoints, so that the base rule's rare runners do not blow up the inverse.

**Test.** 18,136 base-rule trades 2018 to 2026, a 126-cell grid with in-sample and out-of-sample halves; repeated on 2026-11-02 for the on-time version of the base rule.

**Result.** Base rule -$8.91 a contract; plain inverse -$12.79 because flipping costs about $19. Every fixed stop is negative (best, $1,200: -$11.6) and every grid cell is negative. The inverse makes +$155 on base-rule trades that never reach +$600 and loses $912 on those that do. On-time base rule: plain inverse -$16.18.

**Verdict.** No rule separates the base rule's runners from reversals in time; do not trade the inverse of slow losers.

## L0276 · Inverse of the losing February to August book

*study · NQ; ES · Session · closed: costs eat the edge · 2026-12*

*As reported, not re-verified: 4,195 trades*

**Idea.** Trade the mirror image of the whole book that lost reliably.

**Test.** Mirror of the simulated-account book at the same fills with one and two ticks of slippage, plus the 13 inverse rules that actually ran on the simulated account then (4,195 trades).

**Result.** At the same fills the mirror made +$6.3 and +$3.2 a contract; one tick worse per round trip made it -$2.4 and -$4.5 (t -2.4). The real inverse rules lost -$14.9 a contract (t -3.5).

**Verdict.** Original and inverse both lose: the old book had costs, not direction.
