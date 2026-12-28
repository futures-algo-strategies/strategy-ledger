# Options

5 rejected ideas. Columns and units are explained in the README.

## L0311 · 0DTE deep in-the-money option pressure residual

*study · SPY · 15-min forward return · closed: data or code error · 2026-08*

**Idea.** Measure buying or selling pressure in same-day-expiry SPY options at about 0.80 delta from quote data, and use it to predict the next 15 minutes of SPY.

**Test.** 417,682 residual rows over 1,136 sessions (2021-08 to 2026-08) rebuilt from an options quote pull; then an anchor-free redesign using the change in the put-minus-call implied volatility.

**Result.** The first result (call-minus-put quintile t +6.87) vanished once price displacement from the 09:35 anchor was controlled and on raw returns (spread negative in 5 of 6 years). The anchor-free version was flat: every quintile |t| under 1.6 and the yearly sign flips.

**Verdict.** Deep in-the-money 0DTE quote data carries no 15-minute directional information about SPY; the apparent signal came from within-day demeaning.

## L0312 · Signed 0DTE option premium flow as a predictor

*study · SPY; ES · 1-min bars, 15 to 150-minute horizon · retracted: data or code error · 2026-08*

**Idea.** Sign each 0DTE SPY option trade as bought or sold, net call premium against put premium each minute, rank the minute within its day, and expect the index to drift the way the strongest flow points.

**Test.** 628 sessions and 244 million option trades, 2024-02 to 2026-08, top minus bottom quintile forward returns.

**Result.** With the original ranking the spread was +2.18 basis points at 120 minutes, but that ranking used the whole day (later bars). Every causal ranking gives a negative raw result: expanding same-day rank -0.162 basis points, trailing 60 minutes -0.119, fixed thresholds from the prior 20 sessions -0.400.

**Verdict.** The headline was a look-ahead in the within-day ranking; no real-time monitor should be built on it.

## L0313 · SPY 0DTE straddle after a deep squeeze

*entry · SPY; NQ · 0DTE · closed: no edge · 2026-10*

![Squeeze straddle: buy a same-day at-the-money straddle after a deep, aged squeeze, expecting a release](../charts/L0313.svg)

**Idea.** Buy the at-the-money 0DTE straddle after a deep, aged NQ squeeze, expecting a release.

**Test.** 370 events priced on per-minute option quotes against random minutes.

**Result.** Realised over implied is 0.73 against 0.71 at random minutes; long straddles lose $9 to $20 a contract; short-to-expiry +$8 to +$13 against +$8 to +$20 at random minutes.

**Verdict.** The squeeze adds nothing over the ordinary variance premium.

## L0314 · End-of-day distance SPY verticals by slow / fast day

*gate · SPY · 0DTE · closed: no edge · 2026-11*

*As reported, not re-verified: 48 trades*

**Idea.** Trade the end-of-day distance SPY vertical spreads only on slow, middle or fast days.

**Test.** About 35 to 48 trades per regime.

**Result.** +10.3, +12.8 and +9.6 cents by slow, middle and fast.

**Verdict.** No difference; the trade is already all-weather.

## L0315 · Short SPY 0DTE straddle on forecast-quiet days

*entry · SPY · 0DTE, 10:31 to 15:55 · closed: costs eat the edge · 2026-11*

**Idea.** Sell the at-the-money 0DTE straddle (or an iron condor) at 10:31 on days a quiet-day forecast flags.

**Test.** Against ungated days and 100 random-day placebos.

**Result.** Gated straddle +$12 and +$13 a day per lot, placebos 77 and 80 of 100, t 0.93. Gate days are more overpriced (mid $2.50 against realised $2.14) but spread and fees eat it; the condor was untestable (26 fillable days).

**Verdict.** Fails.
