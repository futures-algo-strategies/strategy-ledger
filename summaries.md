# Summaries: 146 ideas without a full entry

Short notes on the ranked ideas that have no full entry. The rules and settings are left out on purpose. The levels are explained in `RANKING.md`.

## R001. Midday flow day-hold

Level 5. NQ, ES.

- **What looks good:** +$364 a trade on NQ and +$261 on ES in the back-test, t 3.0 and 3.4. Forward is ahead of that on both.
- **What is weak:** It trades on only some days, so there are just 20 forward trades in each market.

## R002. Channel breakout with a prior-day filter

Level 5. NQ, ES.

- **What looks good:** +$160 a trade on NQ and +$82 on ES, t 3.4 and 3.2. Forward results are normal for it.
- **What is weak:** The forward average is only +$59 on 37 NQ trades. The same rule failed on RTY and YM.

## R003. Channel breakout gated by a slower volume oscillator

Level 4. NQ, ES.

- **What looks good:** +$345 a trade on NQ with t 4.6 and 8 of 8 years positive; +$170 on ES with t 3.6.
- **What is weak:** About zero in 2014-18, and only 11 forward trades so far.

## R004. Short after a long one-sided stretch in a volume oscillator

Level 4. NQ.

- **What looks good:** +$580 a trade, t 3.1, and better than all 20 random-entry runs.
- **What is weak:** Flat or negative in 2019-21. Only 9 forward trades.

## R005. Month-end calendar effect in bonds

Level 4. TLT.

- **What looks good:** +0.39 % a month over 292 months, t 4.2, with the same sign in six other bond funds.
- **What is weak:** Weak on Treasury futures and down in 2026. No forward record yet.

## R006. Daily dip buying on index ETFs

Level 4. QQQ, SPY.

- **What looks good:** Passed on 1999-2010 data that played no part in finding it, and on three other index funds.
- **What is weak:** Since 2011 it has only tied holding a small steady position at the same risk.

## R007. Noise-band intraday momentum

Level 4. NQ.

- **What looks good:** +$166 a trade, t 3.5, and +$210 on a slower version. Forward results are ahead of both.
- **What is weak:** It fails on ES, and ten days made 90 % of the recent profit. The back-test used bars, not ticks.

## R008. Fair-value-gap retrace

Level 4. NQ.

- **What looks good:** +$55 a trade, t 2.8, and all 13 nearby settings were positive too.
- **What is weak:** ES and ten other markets fail. 2026 alone is 36 % of the whole profit and 45 % of the profit since 2023.

## R009. Moving-average cross trend rule

Level 4. NQ.

- **What looks good:** +$166 a trade, t 2.67, positive in 8 of 8 years, and better than all 20 random-entry runs.
- **What is weak:** ES, YM and RTY fail, faster and slower bars lose, and there are only 4 forward trades.

## R010. Volume-oscillator trend rule

Level 4. NQ.

- **What looks good:** +$67 a trade on 1,895 trades, t 2.3.
- **What is weak:** Forward it lost $154 a trade over 35 trades. ES, YM and RTY fail, and it often trades the same moves as another trend rule here.

## R011. Stacked averages with a second-market filter

Level 4. NQ.

- **What looks good:** +$124 a trade, t 2.3, better than all 20 random-entry runs, and forward results are ahead.
- **What is weak:** Ten trades made 71 % of the profit. The back-test also leaves out mid-March to mid-June 2026, because the NQ price data for those months was bad.

## R012. Morning flow fade

Level 3. NQ.

- **What looks good:** +$181 a trade in the back-test, and +$805 a trade over 17 forward trades.
- **What is weak:** It failed its held-back test, with both ES and NQ negative there. t is only 1.9.

## R013. Morning flow fade with a skip rule

Level 3. NQ.

- **What looks good:** Nearly all the profit sat on the days the skip rule keeps.
- **What is missing:** The skip rule was found by looking back.
- **What would settle it:** A forward record of the kept days and the skipped days, side by side.

## R014. Tight-range failed breakout, short side

Level 3. NQ.

- **What looks good:** +$54 a trade, t 2.7, and the average grew from period to period.
- **What is weak:** It made nothing before 2023, and forward it lost $66 a trade over 19 trades.

## R015. Second entry on a flow day-hold

Level 3. QQQ.

- **What looks good:** The only one of ten order-flow rules tested together that passed: +0.16 % a trade, t 2.6.
- **What is weak:** Weak in 2026, and about zero or worse in 2018-21.

## R016. Index hold with an intraday lean

Level 3. QQQ.

- **What looks good:** 27.9 % a year against 17.8 % for holding the fund, with a smaller worst drop.
- **What is weak:** It works on QQQ only, made about nothing in 2014-17, and trades a lot.

## R017. Trend rules only in one daily market state

Level 3. NQ.

- **What looks good:** A breakout rule made +$384 to +$723 a trade in this market state, against -$29 to +$84 outside it.
- **What is weak:** It was found by screening rules that had already been picked, which flatters the result.

## R018. Earlier flow reading on news days

Level 3. NQ, ES.

- **What looks good:** Positive on both NQ and ES, with t near 3.
- **What is missing:** It was found by looking back, not predicted. A related test found that deciding earlier was worse.
- **What would settle it:** One test on a later 18 months that played no part in finding it.

## R019. Delayed channel-breakout entry

Level 3. NQ.

- **What looks good:** +$308 a trade against +$153 for the normal entry, and it passed a bar set in advance.
- **What is weak:** It failed on ES, and there are only 14 forward trades.

## R020. Hourly channel fade, long only

Level 3. NQ.

- **What looks good:** Positive in 7 of 8 years, and in an older period it was not built on.
- **What is missing:** The worst drop was very large for one contract, and a rising market helped it.
- **What would settle it:** A forward test on simulated trades.

## R021. Leveraged index fund after a deep pullback

Level 3. S&P.

- **What looks good:** Added 4.4 % a year over steady leverage on 1928-79 data that played no part in building it.
- **What is weak:** t 1.56 is under its bar, and the worst drop was 60 %.

## R022. Several lower closes in a row, daily swing long

Level 3. NQ, QQQ.

- **What looks good:** 82 % wins on 40 futures trades since 2023, and positive on the index fund since 1999.
- **What is missing:** It beat only 76 % of random holds of the same length in 2023-24, so much of it may be the rising market.
- **What would settle it:** A forward test on simulated trades.

## R023. Pre-open range break that fails

Level 3. NQ.

- **What looks good:** Positive in all 8 years tested.
- **What is missing:** The two most recent years are too thin to prove anything. Three trades in four lose.
- **What would settle it:** A check of how many of its good days an ordinary breakout rule would also catch.

## R024. Join after a very stretched close

Level 3. NQ.

- **What looks good:** +$45 a trade, positive in 4 of 4 years, and better than 19 of 20 random-entry runs.
- **What is weak:** t 1.75 by day, under the bar of 2. ES, YM and RTY lose.

## R025. Volatility-band break with an extreme oscillator

Level 3. NQ.

- **What looks good:** Positive in 6 of 8 years, before and after 2025.
- **What is missing:** It fails on ES and partly repeats other trend rules.
- **What would settle it:** A forward test on simulated trades.

## R026. Volume-oscillator trend rule, slower bars

Level 3. NQ.

- **What looks good:** +$183 a trade, positive in 7 of 8 years.
- **What is weak:** Better than 17 of 20 random-entry runs, just under its bar of 19.

## R027. Slow trend on commodity funds

Level 3. Commodity funds.

- **What looks good:** 2.2 % a year over Treasury bills, with both halves of the history positive.
- **What is weak:** t 1.81, and the cost of borrowing shares is not counted.

## R028. Selling short-dated index puts after an up morning

Level 3. SPY options.

- **What looks good:** Positive in both periods tested.
- **What is missing:** It is the best of several versions, and part of the first day has no option prices.
- **What would settle it:** One test on complete option quotes.

## R029. Trend rule on a leveraged index fund

Level 3. TQQQ.

- **What looks good:** Beat holding the fund at the same risk, over all years and since 2010.
- **What is missing:** Weaker on the S&P 500 and nothing on small caps. Whoever wrote the rule had already seen these years.
- **What would settle it:** A paper log with the settings left alone.

## R030. Expiration-day short

Level 3. QQQ.

- **What looks good:** t 2.7 on 168 trades, and two other index funds agree.
- **What is missing:** It is the one lead from 73 rules tested, and it trades about 7 times a year.
- **What would settle it:** A paper log, which will take years.

## R031. Oscillator dip in an up-trend

Level 2. YM, RTY.

- **What looks good:** In a full replay it made +$23.50 a trade on YM and +$20.70 on RTY, better than all 20 random versions on both. The forward test is slightly positive so far.
- **What is weak:** The same replay failed on NQ (+$9 a trade, better than only 9 of 20 random versions) and on ES. The forward record is too short to tell.

## R032. Gap retest short

Level 2. NQ.

- **What looks good:** +$220 a trade at 67 % wins in bar tests, and +$37 in quarters that played no part in building it.
- **What is weak:** In a full replay of 122 contract periods it fired only 13 times and showed no edge.

## R033. Fast-snap rule

Level 2. NQ.

- **What looks good:** +$23 a trade in the back-test, t 2.3, and +$379 over 13 forward trades.
- **What is weak:** A replay of those same forward weeks lost $107 a trade, so the forward result may be luck with fills.

## R034. Larry Williams volatility breakout

Level 2. NQ.

- **What looks good:** +$218 a trade in the back-test and +$1,549 over 19 forward trades.
- **What is weak:** It did not beat random entries by enough.

## R035. Regression-channel fade

Level 2. NQ.

- **What looks good:** +$103 a trade in the back-test, t 2.9.
- **What is weak:** Forward it lost $1,249 a trade over 11 trades, and it was negative in 2014-18. It has been taken off.

## R036. Join a band stretch

Level 2. NQ.

- **What looks good:** 79 % wins and one strong forward spell.
- **What is weak:** The whole edge depends on about one second of entry price.

## R037. Joins where several levels line up

Level 2. NQ.

- **What looks good:** +$251 a trade over 82 forward trades.
- **What is weak:** None of the 16 versions passed in the back-test, and YM and RTY fail.

## R038. RSI divergence rule

Level 2. NQ.

- **What looks good:** +$61 a trade since 2023.
- **What is weak:** t 1.5, and one bar of delay removes the profit. Forward it lost $54 a trade over 42 trades.

## R039. Failed-breakout rule

Level 2. NQ.

- **What looks good:** +$33 a trade over 80 forward trades.
- **What is weak:** It failed when the back-test was repeated independently.

## R040. Stacked-averages trend rule

Level 2. NQ, ES.

- **What looks good:** +$56 a trade in the back-test, t 2.6.
- **What is weak:** Forward it lost $171 a trade over 153 NQ trades. It has been taken off.

## R041. Flow signals traded with same-day options

Level 2. QQQ, SPY, XSP, SPX, IWM.

- **What looks good:** Options can express a flow signal with a fixed worst loss, and one fund looked better than the others.
- **What is weak:** The difference came from one strong recent quarter, which is not evidence.

## R042. Target kept in front of an average

Level 2. MNQ, NQ.

- **What looks good:** A small exit improvement that may be real.
- **What is weak:** It is worth about a quarter of what the rule needs to break even.

## R043. One index against another's opening move

Level 2. NQ, YM, MNQ.

- **What looks good:** The sign held on data that played no part in finding it.
- **What is weak:** Too few events to say anything firm.

## R044. Oscillator already extreme at entry

Level 2. NQ.

- **What looks good:** Trades that started at an oscillator extreme did somewhat better.
- **What is weak:** It is a pattern noticed afterwards, not a tested rule.

## R045. Fade a big bar at a far stretch

Level 2. NQ, ES, YM, RTY.

- **What looks good:** One combination of settings was clearly positive.
- **What is weak:** Its neighbours were not, which usually means luck.

## R046. Skip days that look slow by mid-morning

Level 2. NQ, ES.

- **What looks good:** Slow days can be recognised early to some degree, and trend rules do worse on them.
- **What is weak:** Skipping those days needs a forward record before it can be trusted.

## R047. Fade after a quiet stretch

Level 2. MNQ, NQ.

- **What looks good:** Fading the first spike out of a quiet stretch did better than fading a slow grind.
- **What is weak:** The best mechanical version is too small to stand as a strategy.

## R048. Larger size on days forecast to be wild

Level 2. NQ, ES.

- **What looks good:** A weak pass when applied to a group of rules together.
- **What is weak:** It does not hold rule by rule.

## R049. Stretch as a size dial on a trend rule

Level 2. NQ.

- **What looks good:** Passed on held-back trades.
- **What is weak:** The trade list had already been filtered, and it only changes size, not which trades are taken.

## R050. Join a band stretch in gold

Level 2. GC, CL.

- **What looks good:** Positive on gold in recent data.
- **What is weak:** The profit is the 2025-26 gold trend, and crude does not agree.

## R051. Trend rule only at a moderate stretch

Level 2. NQ.

- **What looks good:** Trades taken at a moderate stretch did better than the rest.
- **What is weak:** Found by looking back. The same idea failed when it was tested on another trend rule.

## R052. Skip trades in very high volatility

Level 2. NQ.

- **What looks good:** Skipping very volatile conditions helped one breakout rule.
- **What is weak:** It helped that rule only.

## R053. Filter for a quiet prior day

Level 2. NQ.

- **What looks good:** Trades after a quiet day looked better for one momentum rule.
- **What is weak:** It is only recorded for now, because the difference is not firm enough to act on.

## R054. Sizing a flow day-hold by conditions at entry

Level 2. NQ, ES.

- **What looks good:** Some conditions at entry went with better days.
- **What is weak:** Too weak to set position size by.

## R055. Intraday signals traded as same-day option buys

Level 2. SPY.

- **What looks good:** Two rules with large moves per trade kept an edge when bought as same-day options.
- **What is weak:** For every other rule the option premium ate the profit.

## R056. Resting at the bid or ask for a few seconds

Level 2. NQ, ES.

- **What looks good:** Saved 0.6 to 1.5 ticks a fill. It would help every thin idea in this ledger.
- **What is missing:** That comes from a pricing model, not from real fills.
- **What would settle it:** A replay of one complete rule using this order type, including the orders that never fill.

## R057. Entries only while a slower trend trade is open

Level 2. NQ, ES.

- **What looks good:** Second entries during a slower trend trade did better.
- **What is weak:** Most of that is the slower trade's own profit, counted again.

## R058. Channel cross variants

Level 2. NQ, ES.

- **What looks good:** One version on ES was positive.
- **What is weak:** All the NQ versions fail.

## R059. Volatility squeeze breakout

Level 2. NQ, ES.

- **What looks good:** Positive on a small sample.
- **What is weak:** Too few trades to tell from luck.

## R060. Channel breakout with an oscillator gate

Level 2. NQ.

- **What looks good:** Results changed smoothly across channel lengths, which is a good sign.
- **What is weak:** It was overtaken by a simpler version of the same breakout.

## R061. Short-lookback channel breakout

Level 2. NQ, ES.

- **What looks good:** Slightly positive in bar tests.
- **What is weak:** It never had a full tick-by-tick replay.

## R062. Trend entries only in a quiet market

Level 2. NQ, ES, YM, RTY.

- **What looks good:** Trend entries did better when the market had been quiet.
- **What is weak:** The same filter on another rule turned out to be the time of day in disguise.

## R063. Session and side filter on a fast scalp

Level 2. NQ.

- **What looks good:** Removes a large share of the losing trades.
- **What is weak:** What is left sits near zero. Cutting losers is not the same as having an edge.

## R064. In-house trend indicator, long

Level 2. NQ.

- **What looks good:** Its simulated-account result agrees with its history, which few ideas here can say.
- **What is weak:** The edge is thin.

## R065. Tape-flow cycle as a clock for index futures

Level 2. ES, NQ, SPY, QQQ.

- **What looks good:** The direction was right more often than not.
- **What is weak:** A few days made most of the profit, and it needs many more forward days.

## R066. Oscillator curl with a trend gate

Level 2. ES.

- **What looks good:** The best-behaved setting found on ES.
- **What is weak:** It was tested over one rising year only.

## R067. Retest of the prior value area

Level 2. ES, NQ, RTY, YM.

- **What looks good:** Positive on several index futures.
- **What is weak:** A few large trades carried it, and it never had a proper back-test.

## R068. Pullback rule with a chop filter

Level 2. NQ.

- **What looks good:** Of several filters tried on a losing rule, this was the one that held up.
- **What is weak:** The sample is small and the test was never repeated.

## R069. 30-minute opening-drive wick pullback

Level 1. NQ, MNQ, ES.

- **Why it was closed:** Before 2023 it cannot be told from random long trades, and it only trades about 13 times a year.

## R070. Another trader's simple system: opening-bar break, EMAs, CVD

Level 1. NQ, ES, YM, RTY.

- **Why it was closed:** Fails after costs. The opening-break part only works when it is held as a trend, which another rule already does.

## R071. Fading a bearish bar with a trailing runner

Level 1. RTY, ES, NQ, YM.

- **Why it was closed:** The whole result came from the trailing exit and one quarter, in a simulator that overstates such exits.

## R072. Flow cross with volume skewed to one end

Level 1. ES, NQ, SPY.

- **Why it was closed:** It agreed on two symbols and two methods, but it improved the quality of trades and not the profit. The rule under it later failed.

## R073. Flow rules replayed after they were stopped (Disagree, QQQ-Leads, ignored flow signal)

Level 1. NQ, QQQ, SPY.

- **Why it was closed:** One rule had a hot spell during a single sell-off and the others kept losing. Nothing in it reverses the decision to stop them.

## R074. Ignored flow signal against the trend

Level 1. ES, NQ.

- **Why it was closed:** It made results swing more instead of making them better, and the rule under it later failed.

## R075. Ignored flow signal with an oscillator gate

Level 1. NQ, ES.

- **Why it was closed:** Chosen after seeing the results, on a history that had been reconstructed. The rule under it did not repeat.

## R076. Ignored flow signal with the SPY-disagree gate

Level 1. NQ.

- **Why it was closed:** Looked like a small improvement in one period and did not survive a longer history.

## R077. Inverse scan of losing strategy legs: rejected and watch-list legs

Level 1. RTY, YM, GC, NQ, NG, CL.

- **Why it was closed:** The losing parts were a few large losses, too small after costs, or no longer trading. Turning them around made nothing.

## R078. Inverse-needle sweep of failed strategies

Level 1. NQ, ES, YM.

- **Why it was closed:** Every failed strategy was turned around and tested the other way. None passed after costs.

## R079. Inverting the losing flow rules

Level 1. NQ.

- **Why it was closed:** The losses came from a handful of stop-outs, not from being wrong about direction, so there was nothing to turn around.

## R080. Long after a flush into an average

Level 1. NQ, YM, ES, RTY.

- **Why it was closed:** Picked from many combinations in a simulator that overstates trailing exits, and never confirmed tick by tick.

## R081. Long after an ignored bearish flow signal

Level 1. NQ, ES, YM, RTY, QQQ, SPY.

- **Why it was closed:** The strongest part of its family at the time, but the edge vanished on a longer history.

## R082. Losing-streak pause on the day-hold, the fade and trend rules

Level 1. NQ, ES.

- **Why it was closed:** Pausing after losses did not hold up on unseen data. Stops, time checks and a daily loss cap failed as well.

## R083. Morning flow fade with a stop

Level 1. NQ, MNQ.

- **Why it was closed:** A stop limits the bad days but costs about a third of the profit. The large drops come from losing streaks, not from one bad day.

## R084. NQ against ES spread keyed on QQQ-minus-SPY flow

Level 1. NQ, ES, QQQ, SPY.

- **Why it was closed:** A consistent but tiny effect, far smaller than the cost of trading two markets at once.

## R085. Overnight hold by the sign of the day's flow

Level 1. NQ, QQQ.

- **Why it was closed:** The effect is weak, and the parent rule did not repeat. Only a research log is kept.

## R086. Pullback bar inverted by a volume-profile level

Level 1. RTY, YM, NQ.

- **Why it was closed:** One thin candidate out of 36 combinations. The rest came from a single three-month stretch.

## R087. Pullback bar with a break-even gate

Level 1. NQ, RTY, YM, ES.

- **Why it was closed:** Positive only in the bar simulator, which is known to flatter this kind of exit. It was never confirmed tick by tick.

## R088. Pullback bar with a trailing runner

Level 1. RTY.

- **Why it was closed:** Same sign on new data but a quarter of the size, in a simulator that overstates trailing exits.

## R089. QQQ flow confirmation of SPY crosses and ignored signals

Level 1. NQ, ES, SPY, QQQ.

- **Why it was closed:** The best filter in its group and consistent in direction, but the signal is worth about 0.01 % a trade and costs are larger.

## R090. QQQ flow persistence and next-hour drift

Level 1. NQ, QQQ.

- **Why it was closed:** Order flow does continue a little into the next hour, but the move is too small to pay for the trade.

## R091. Rejection wicks at yesterday's busiest price

Level 1. ES, NQ, RTY, YM.

- **Why it was closed:** Passed a simple screen only. Later tests of similar price levels failed.

## R092. Stretch-band continuation and breakout past 3 ATR

Level 1. NQ, ES.

- **Why it was closed:** The direction is right, but the entry comes late, on momentum days that other rules already trade. Costs take the rest.

## R093. The ignored flow signal (price ignores a bearish flow cycle)

Level 1. ES, NQ.

- **Why it was closed:** A real effect that is smaller than trading costs, and it disappears with one bar of delay.

## R094. Trimming entry types on a levels rule

Level 1. ES, NQ.

- **Why it was closed:** Dropping one losing entry type brought it to about break-even on the data used to choose it. It was never tested on new data.

## R095. Volume-pace fade

Level 1. NQ.

- **Why it was closed:** 7 of its first 8 forward sessions were green, but the back-test loses in every quarter. Random versions produce runs that good by luck.

## R096. VWMA slope gates on the bot entries

Level 1. NQ.

- **Why it was closed:** The pattern described which moments had been picked, not something the market does. A few days made all of it.

## R097. 15-minute regression-slope trend read as a gate on the bots

Level 0. NQ, ES.

- **Why it was closed:** Reading the slower trend first helped none of the rules it was tried on.

## R098. 60-minute time stop on trades that have not moved

Level 0. NQ.

- **Why it was closed:** Trades that have not moved after an hour are usually already losing, and they recover part of it if left alone.

## R099. A trading game's day-trader setups (opening range, VWAP) and a trend-day version

Level 0. NQ, ES, YM, RTY.

- **Why it was closed:** The game's setups have no edge on real prices, and the trend version is a weaker copy of another rule here.

## R100. Average cross in a quiet market

Level 0. NQ, ES.

- **Why it was closed:** The filter looked strong until it turned out to be a time-of-day effect: right after the 18:00 reopen it lets almost every trade through. Trading that hour without the filter did better.

## R101. Battery of 15 scalp setup families, fixed ATR bracket

Level 0. NQ.

- **Why it was closed:** Fifteen scalp setups were tested with the same stop and target. They passed about as often as random entries.

## R102. Bearish ignored flow signal (short after an ignored bull cycle)

Level 0. SPY.

- **Why it was closed:** As a short signal it added nothing over shorting at similar moments.

## R103. Breakeven stop on runners and high-frequency rules

Level 0. NQ, ES, YM, RTY.

- **Why it was closed:** Moving the stop to break-even failed at every trigger. The trades it closes are, on average, winners.

## R104. Combined SPY + QQQ tape flow series

Level 0. SPY, QQQ.

- **Why it was closed:** Adding the flow of two index funds together made a different chart but no edge.

## R105. Cycle Quality (fast/slow flow separation) entry filter

Level 0. SPY, QQQ, NQ, ES.

- **Why it was closed:** The tenth order-flow filter at entry to be tested, and the tenth to fail.

## R106. Daily profit locks and loss caps

Level 0. NQ.

- **Why it was closed:** No daily limit passed. Locking in a profit cuts the few big days that make the money.

## R107. Dealer gamma (GEX) walls as targets and bounce points

Level 0. ES, NQ.

- **Why it was closed:** Dealer gamma levels were neither better targets nor better bounce points than ordinary prices.

## R108. Decel gate on the ignored flow signal (bear cycle with net buying)

Level 0. SPY, QQQ.

- **Why it was closed:** Slowing order flow did not make a good filter.

## R109. Entry census 2: the 38 never-tested bot entries

Level 0. NQ, ES, YM, RTY.

- **Why it was closed:** 38 entries that had never been tested were run together. Almost none survived, about what luck would give.

## R110. Entry-time cut-offs and equity-curve throttles

Level 0. NQ.

- **Why it was closed:** Stopping at a set time of day, or after a losing spell, did not improve anything.

## R111. Exit after N closes through a volume-weighted average (trail)

Level 0. NQ, ES.

- **Why it was closed:** Leaving after closes through an average gave up most of the profit of the rule it was tried on.

## R112. Fading failed breakouts of standard levels

Level 0. NQ, ES.

- **Why it was closed:** The fourth test of fading failed breaks of common levels, and the fourth with nothing in it.

## R113. Far target with the runner rule as the main exit

Level 0. NQ, ES.

- **Why it was closed:** Clever exits cut the winners. The size of the stop and the room to run mattered, not the exit rule.

## R114. Fast-snap rule, early version

Level 0. NQ, ES.

- **Why it was closed:** Costs are large next to the average trade. The good recent quarter was three big winners, not evidence.

## R115. Fifteen classic strategies on tick bars against minute bars

Level 0. NQ, ES.

- **Why it was closed:** Fifteen classic strategies were compared on tick bars and minute bars. Tick bars added nothing, and the one pass was too thin.

## R116. Fifteen-minute versions of the entry set

Level 0. ES, NQ.

- **Why it was closed:** A quick look was promising. The full test showed it was a fluke.

## R117. Flow rules (ignored flow signal, QLead, Disagree) on the faithful rebuild

Level 0. NQ, ES, QQQ.

- **Why it was closed:** The first good results measured a different signal because of a data bug. Measured correctly, it is flat to negative.

## R118. Flow strategy family, first clean causal run

Level 0. NQ.

- **Why it was closed:** The large early results used information from the future. Without it, the entries say almost nothing about direction.

## R119. Gold and crude: mirrors and recent-years-only screens

Level 0. GC, CL.

- **Why it was closed:** Rules that worked only in recent years passed about as often as luck would allow.

## R120. Golden-cross (SMA 50 / 200) trend gate

Level 0. NQ, ES.

- **Why it was closed:** Trading only with the 50 / 200 average trend made both rules it was tried on worse.

## R121. Ignored flow signal on SPY flow: long when price ignores bearish flow

Level 0. NQ, ES, SPY.

- **Why it was closed:** The replay profit came from using information from the future and from a short history.

## R122. Measured move (AB = CD) entry, target and filter

Level 0. NQ, ES.

- **Why it was closed:** Tested as an entry, a target, a filter and a reason to skip. None worked, and long trends kept going past the measured target.

## R123. Move starts, cumulative flow supports, enter

Level 0. NQ, SPY, QQQ.

- **Why it was closed:** Order flow at the entry and during the move was tested in every form. None beat random entries.

## R124. Night entries and overnight holds for the bot's rules

Level 0. NQ.

- **Why it was closed:** Night entries had no edge.

## R125. Option premium flow as a flag on ignored flow signal trades

Level 0. SPY.

- **Why it was closed:** Option premium flow added only noise.

## R126. Peak-giveback stop on the runners

Level 0. NQ, ES.

- **Why it was closed:** Leaving after giving back part of a gain looked good in a quick simulation and did not repeat tick by tick.

## R127. Premise-invalidation and divergence exits on trend rules

Level 0. NQ, ES.

- **Why it was closed:** Leaving when the original reason for the trade was gone did not beat simply holding.

## R128. Pyramid add with breakeven stop and ATR trail

Level 0. NQ.

- **Why it was closed:** The quick simulation assumed perfect fills at the add and trail prices. The tick-by-tick replay rejected it.

## R129. Recent 5-minute key bar as a direction gate

Level 0. NQ, ES.

- **Why it was closed:** A recent large bar said nothing useful about direction.

## R130. Relative volume and volume-slope gates

Level 0. NQ, ES.

- **Why it was closed:** Filters on relative volume passed about as often as chance.

## R131. Runner exit rules (22 rules) on trend hosts

Level 0. NQ, ES.

- **Why it was closed:** 22 ways to trail a winner were tried on trend rules. None beat the plain exit.

## R132. Scale-out partial exits on the runners

Level 0. NQ, MNQ.

- **Why it was closed:** Taking part of the position off early cost profit and did not reduce the worst drop.

## R133. Scratch if under water at 90 seconds, applied to automated rules

Level 0. NQ.

- **Why it was closed:** Trades that end well often start with a loss, so leaving early cuts the winners.

## R134. Seventeen runner exit rules against a wide bracket

Level 0. NQ.

- **Why it was closed:** A wide stop and a close at the end of the session beat all 17 exit rules.

## R135. Stop width on the ignored-signal flow entry

Level 0. NQ.

- **Why it was closed:** The original stop was already about right. A tighter one was recommended at first and then withdrawn.

## R136. Stretch bands as a filter on rule entries

Level 0. NQ, ES.

- **Why it was closed:** How far price is stretched did not separate good trades from bad for any family of rules.

## R137. Stretch-band tag as an overlay on every bot rule

Level 0. NQ.

- **Why it was closed:** Knowing how stretched the price is did not help the rules as a group.

## R138. Swing-frame range expansion breakout (forum setup)

Level 0. NQ, MNQ.

- **Why it was closed:** A setup from a trading forum. It did no better than random entries.

## R139. Tape flow at other times of day as a day-hold signal

Level 0. SPY, NQ, ES.

- **Why it was closed:** The same measurement at other times of day carried no information.

## R140. Tape-flow alignment as a tailwind filter on other entries

Level 0. NQ, ES.

- **Why it was closed:** Agreeing with order flow did not improve other entries.

## R141. The moving 1-minute VWMA as a profit target

Level 0. NQ.

- **Why it was closed:** Using a moving average as the profit target made every rule worse.

## R142. Time caps, clock cuts and giveback stops on long holds

Level 0. NQ, ES.

- **Why it was closed:** Leaving by the clock cuts the few long winners that make the money.

## R143. VWAP standard-deviation band location as a gate

Level 0. NQ, ES.

- **Why it was closed:** Where price sits against the VWAP bands did not separate good trades from bad.

## R144. Widen the bracket to make a losing leg invertible

Level 0. ES.

- **Why it was closed:** The losses came from the first minutes after entry, so a wider stop and target did not turn them into a profit.

## R145. Widening brackets to enlarge an invertible loss

Level 0. ES, YM.

- **Why it was closed:** A losing rule cannot be made worth reversing by widening its stop and target. The effect sits close to the entry.

## R146. With-flow against against-flow split on rule trades

Level 0. NQ, SPY, QQQ.

- **Why it was closed:** Trades with the flow did better mostly because the day was going that way. The flow added nothing of its own.
