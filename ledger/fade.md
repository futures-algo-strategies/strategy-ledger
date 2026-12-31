# Fades and mean reversion

34 rejected ideas. Columns and units are explained in the README.

## L0024 · Symmetric fade of a 2 ATR stretch from the 15-minute VWMA

*entry · ES; NQ; RTY; YM · 3-min · closed: no edge · 2026-07 · early quick simulation*

![Stretch fade: buy when price is 2 ATR or more below the 15-minute VWMA, with an equal stop and target](../charts/L0024.svg)

**Idea.** Fade both ways: long when price is 2 ATR or more below the 15-minute volume-weighted moving average (VWMA) and short when it is that far above, with equal stop and target.

**Test.** About 443,000 simulated trades on 3-minute snapshots, sliced by stretch size and by chop, Hurst and slope regimes.

**Result.** Long and short pay alike, so it is not drift, but every cell wins 48 to 51.4 % at one-to-one. No regime filter lifts it; the only cells above 52 % are longs while the VWMA is rising steeply, which is trend again.

**Verdict.** Naive mean reversion to the VWMA has no edge.

## L0025 · Wick into a zone while two volume-weighted averages are stretched apart

*entry · ES; NQ; RTY; YM · 1- to 3-min · closed: did not hold out of sample · 2026-07 · early quick simulation*

*As reported, not re-verified: 10 trades*

![Zone wick fade: buy a wick into a zone while the fast average is stretched far below the slow one](../charts/L0025.svg)

**Idea.** Long a 1-minute wick that dips into a higher-timeframe price zone while the 1-minute volume-weighted average is extended far from the 15-minute one, targeting a return to the 15-minute average.

**Zones.** Higher-timeframe zones: narrow price bands where the wicks of several earlier hourly candles ended at about the same price. [How zones are built](../zones.md)

**Test.** Three simulation versions with shifted-zone placebos and a split at 2025.

**Result.** In the training years the zone dip beats the placebo by $30 to $60 a trade; from 2025 it inverts to -$45 to -$346 a trade and is worse than the placebo in 4 of 6 cells. The one 2-minute cell that passes both halves falls from +$97.5 to -$48.7 without its top 10 trades.

**Verdict.** A training-era artifact; fading a stretch into a zone is catching a falling knife.

## L0026 · Band re-entry and wick-rejection fades

*entry · NQ; ES · 1-min and 3-min · closed: no edge · 2026-10*

*As reported, not re-verified: 58 % wins*

![Band re-entry fade: sell the first close back inside a band 2 ATR from the average](../charts/L0026.svg)

**Idea.** After price pushes beyond 2 ATR from the 1-minute VWMA, fade on the first close back inside, or on a wick rejection at the band, or on the bar after a 3-minute close beyond 2.5 ATR; 0.7 ATR target.

**Test.** Bar and tick tests on NQ and ES with band widths of 1.5 to 2.5 ATR, several stops and targets, mirrors and exact inverses.

**Result.** Re-entry fade: NQ -$22.8 a trade on 23k trades with 58 % wins, ES -$45.0, NQ 3-minute -$28.6. Its exact inverse also loses (NQ -$17.9, gross -$3.9). Wick-reject entries make -$19 to -$27 on NQ; the 3-minute wick fade makes -$14.1.

**Verdict.** Both sides lose before costs; nothing to fade and nothing to invert.

## L0027 · Context factors for the mechanical stretch scalp

*study · NQ; MNQ · 1, 3, 5 and 15-min · closed: no edge · 2026-10*

*As reported, not re-verified: 523 trades*

**Idea.** Ask whether any single observable context makes the mechanical fade or join scalp profitable: signal-bar volume, where the bar closes, a rejection wick, slope of the volume-weighted average, 5 and 15-minute average agreement and nearness, and nearness to the running session volume point of control.

**Test.** Same NQ data and fill model as the mechanical scalp, 2023-01 to 2026-09-11, run separately on 1, 3, 5 and 15-minute signals; 61,937 simulated positions; 192 pre-declared cells screened on 2023-24 and checked on 2025-26.

**Result.** Zero of 192 cells passed. Every timeframe lost between $1.07 and $2.38 a position for both fades and joins. The best illustration, 3-minute joins whose signal bar did not close in its favourable third, averaged +$0.70 on 523 trades with a daily t of 0.74 in 2025-26.

**Verdict.** No single context factor rescues the mechanical scalp.

## L0028 · Evening band scalps

*entry · NQ; MNQ; ES · 1-min · closed: no edge · 2026-10*

![Evening band scalp: join a bar that pushes more than 1 ATR away from its volume-weighted average](../charts/L0028.svg)

**Idea.** In the evening session, either join a bar that pushes past 1 ATR from the volume-weighted moving average or fade from the spread, with a 0.7 ATR target, 1 ATR stop and a 5-minute cap.

**Test.** Mechanical version of scalps seen in one evening of manual trading, evening against regular hours.

**Result.** NQ evening -$2.71 and -$2.49 per MNQ, regular hours -$2.44 and -$2.66, ES -$4.7 to -$4.9; gross negative everywhere.

**Verdict.** The evening is no different from the day session; both lose.

## L0029 · Fade a stretch back to the prior session close

*entry · NQ; ES · 1-min entries, 15-min ATR · closed: one market regime only · 2026-10 · replay engine*

![Prior-close fade: buy when price is stretched 2 ATR below the prior session close, target the close](../charts/L0029.svg)

**Idea.** When a minute closes 2, 3 or 4 ATR away from the prior session's last trade at 17:00 Eastern, trade back toward that level with the level as the target, a 1.5 or 3 ATR stop, and either a 120-minute time stop or a hold to the session end.

**Test.** NQ and ES 1-minute bars 2018-10 to 2026-09 (1,998 and 2,022 sessions), 24 pre-stated cells a symbol, with displaced-level, session-VWAP and flipped-side controls and a requirement to pass on both symbols.

**Result.** No cell passed on both symbols (5 of 48 single-symbol passes against about 1 expected by chance). Longs 2 ATR below the close were positive in every exit cell: NQ +$28 to +$90 a trade, ES +$19 to +$43, with ES missing the day-t bar narrowly. On NQ, 2025-26 supplied $105k of the $163k total and 15 percent of profit came from entries in the first five minutes after the 18:00 reopen.

**Verdict.** Closed on the pre-stated bar: a consistent-sign effect that leans on 2025 and on gap-open fills.

## L0030 · Fade back to the 1-minute VWMA from inside the 1 ATR band

*entry · NQ; ES · 1-min and 3-min · closed: no edge · 2026-10*

*As reported, not re-verified: 46 % wins*

![Fade back to the average: sell when price is a short distance above the 1-minute VWMA](../charts/L0030.svg)

**Idea.** When price is 0.25 to 1 ATR away from the 1-minute volume-weighted moving average (VWMA), trade back toward the line.

**Test.** Pre-registered: next-bar fills plus a tick, stop equal to the target, 60-minute cap, from 2023-09, with a with-move mirror and random-direction placebos.

**Result.** NQ -$24.5 a trade with 46 % wins and 0 of 4 years; ES -$44.7 and 0 of 20 placebos beaten. The mirror and the placebos lose the same amount. Price reaches the line first 46 to 47 % of the time against 50 % for a driftless walk. Holding 30 minutes with no stop for the moving line makes -$9.2; the 3-minute frame makes -$23.3.

**Verdict.** The average walks to price; 'it came back to the line' says nothing about direction.

## L0031 · Fade first touch of open plus/minus 1 daily ATR

*entry · NQ; ES · Intraday, daily ATR(14) levels · closed: did not hold out of sample · 2026-10*

*As reported, not re-verified: 50 trades*

![Range-extreme fade: sell the first touch of the session open plus one daily ATR](../charts/L0031.svg)

**Idea.** Fade the first touch of the regular-session open plus or minus one daily ATR(14).

**Test.** 18 NQ cells and ES cells 2018 to 2026, then a pre-registered single-rule re-test with a simple 14-session average instead of Wilder smoothing.

**Result.** First pass: 1 of 18 NQ cells passed (+$20, +$86 and +$347, t 2.30, about 50 trades per half) and 0 ES cells. Re-run with the slightly different ATR: NQ -$109 and +$97 (t -0.2), neighbours from 0.8 to 1.2 ATR swung from -$192 to +$290 with no pattern, ES negative.

**Verdict.** The first pass was one noisy cell; closed with nothing built.

## L0032 · Magnet, snap and continuation by 1-minute average stretch

*study · NQ; MNQ · 1-min band, 30-second samples · closed: no edge · 2026-10*

**Idea.** Test three beliefs about distance from the 1-minute volume-weighted moving average in ATR units: price is pulled back to the line from one band out, snaps out to 2.5, and continues once past 3; then scalp every bucket mechanically with a 0.7 ATR target.

**Test.** Market first-passage odds every 30 seconds, 09:45 to 15:30, 2023 to 2026 (908 days), and a market entry at every sample with a fixed 0.7 ATR target.

**Result.** Inside 2 ATR the odds of moving further out before coming back are about 50 percent in every era. Beyond 2.5 reversion grows: about 47 percent continue at 2.5 to 3 and about 38 percent beyond 4. Every bucket, join and fade, makes about -$1 to -$2 a micro contract, which is the commission.

**Verdict.** No magnet, no snap, and continuation past 3 is wrong for the market; there is no mechanical fade or join scalp in the stretch alone.

## L0033 · Mechanical 1-minute stretch scalp with 15-minute trend

*entry · NQ; MNQ · 1-min · closed: no edge · 2026-10 · bar or data study*

![Stretch scalp: fade the first 1-minute close that is 1 to 2 ATR from the average, with the 15-minute trend](../charts/L0033.svg)

**Idea.** A fixed-rule stand-in for a discretionary scalp: fade the first 1-minute close that moves 1 to 2 ATR away from the 21-bar volume-weighted average, or join the first close 1.5 to 2 ATR away, only when 15-minute ZenTrend (my open-source trend indicator) agrees with the trade side. Target 0.7 ATR capped at 16 points, emergency stop 4 ATR, 180-second clock exit.

**ZenTrend.** It compares how fast a short and a longer regression line are moving. The script is open source. [How it is calculated](../zentrend.md)

**Test.** NQ 1-minute bars with a 1-second tape for fills, modelled as one MNQ, 2023-01 to 2026-09-11, 902 sessions, against a no-trend baseline, a mirrored-side baseline and 20 random-time controls.

**Result.** 23,106 positions lost $1.92 each after costs; 57.86 percent were winners against a 62.74 percent breakeven rate, and all four calendar years were negative. The no-trend baseline lost $1.94 and the mirrored signal $1.68 a position; the rule beat 0 of 20 random-time controls (which lost $1.01 to $1.41).

**Verdict.** The mechanical scalp loses money and is worse than entering at random times, so it was not automated.

## L0034 · Overnight 0.5% drop bounce on index futures

*entry · NQ; ES; YM; RTY; FDAX; FESX · 30-minute drop, 60-minute hold, overnight · closed: depends on a few outlier days · 2026-10*

*As reported, not re-verified: 132 trades*

![Overnight drop bounce: buy after a fall of 0.5 % in 30 minutes, hold 60 minutes](../charts/L0034.svg)

**Idea.** Buy an index future after it falls 0.5% or more in 30 minutes during the overnight session and hold 60 minutes.

**Test.** Post-hoc lead from an earlier dip study (one family of 72 cells), then a pre-stated replication on DAX and Euro Stoxx futures with 200 random draws.

**Result.** NQ made +$138 a contract on about 132 trades a year, but 82% of it came from its 10 best days (the 2020-03 and 2025-04 crash rebounds); without them +$26 a trade. DAX futures made +7 euros a trade (p 0.35 against random) and Euro Stoxx lost 15 euros net.

**Verdict.** Not replicated on clean markets; closed as a rule.

## L0035 · Regression-channel fade to the midline, with chop filters

*entry · NQ; ES; YM; RTY · 5-min · closed: no edge · 2026-10 · bar or data study*

![Regression-channel fade: sell a fresh close above the channel's outer band and exit at the midline](../charts/L0035.svg)

**Idea.** After a fresh close beyond the outer band of a regression channel, fade to the midline with a 1:1 stop and a 60-minute time exit; optionally only in chop (low ADX, high Choppiness, low efficiency ratio).

**Test.** Bar study, train and test, 18 grid cells, four index futures.

**Result.** NQ -$25 train / +$12 test; ES -$37 / -$21; 0 of 18 cells positive on both. Plain Bollinger no different; chop filters negative on all four markets.

**Verdict.** Index futures do not revert to a midline after costs and standard chop filters do not find the days when they do.

## L0036 · Reversion inside a squeeze box

*entry · NQ; MNQ · 1-min box · closed: no edge · 2026-10*

![Squeeze-box reversion: sell a failed poke above a tight 10-bar box, aiming for the midpoint](../charts/L0036.svg)

**Idea.** Inside a tight 10-bar box, fade a touch or failed poke of the edge back to the midpoint or the other edge.

**Test.** 930 NQ days, pre-registered, with a wide-box control.

**Result.** -$1.6 to -$2.1 per MNQ in both halves, same as the control; the edge reverts to the midpoint 21 % of the time.

**Verdict.** Box edges are random prices.

## L0037 · Trading the stretch alert beep

*entry · NQ · n/a · closed: no edge · 2026-10*

![Stretch alert as an entry: trade when price is far from its volume-weighted average band](../charts/L0037.svg)

**Idea.** Use a manual-trading stretch alert (price far from the volume-weighted moving average band) as an entry signal, either joining or fading.

**Test.** Tick test of every alert, about 32 a day.

**Result.** Join -$11.1, fade -$8.6 and a random direction -$10.7 a trade.

**Verdict.** The beep is a veto only, not an entry.

## L0038 · 1-ATR band rules on 30-second bars

*entry · NQ; ES · 30-second (also 15 s, 1, 2, 3 min) · closed: costs eat the edge · 2026-11 · bar or data study*

![Band fade on 30-second bars: sell when price stretches 1 average true range above its volume-weighted average](../charts/L0038.svg)

**Idea.** Run the band fade and join rules (1 average true range around the volume-weighted moving average) on 30-second bars instead of 1-minute bars.

**Test.** NQ ticks 2023 to 2026 with ES as a check; 23 thirty-second lines and 16 neighbouring bar sizes.

**Result.** 0 of 23 and 0 of 16 lines pass; gross -$0.43 to +$0.37 a trade, net about minus costs, no positive year. The 30-second version loses more per day than 1-minute because it trades more.

**Verdict.** Null; the 1-minute version stays the reference.

## L0039 · 30-second persistence fade rule (setup on for 30 s, still on, candle turn)

*entry · NQ; MNQ; MES; M2K · 1-min · closed: did not hold out of sample · 2026-11*

**Idea.** Take a fade only when the setup condition has stayed on for 30 seconds or more and is still on, entering on the forming candle's turn; also tested with a wait for a strong 5-second pace block and with the fade model on top.

**Test.** About 94,000 NQ signals 2025-26 (post-hoc, about 60 cells), then MES and M2K, other timeframes, and six untouched NQ years 2019-2024.

**Result.** NQ 2025-26 regular hours: +$0.42 to +$1.94 a micro depending on the bracket. It did not transfer: MES -$1.56, M2K -$1.24, and NQ 2019-2024 -$1.17 with every year negative. The fade model on top added nothing (take +$0.50 against skip +$0.39), and the wait for a strong pace block was always worse than the candle turn alone.

**Verdict.** The 2025-26 lead was noise; per trade it is no better than the plain candle turn.

## L0040 · Band fade with a candle-turns-against-me exit

*exit · NQ; MNQ · 1-min · closed: no edge · 2026-11 · replay engine*

*As reported, not re-verified: 69 % wins*

![Band fade with a candle-against exit: buy 1 to 2 ATR below the average, leave when a candle turns against the trade](../charts/L0040.svg)

**Idea.** Fade price that is 1 to 2 ATR away from the 21-bar volume-weighted moving average on a 1-minute chart, with a target of 0.7 ATR and a stop of 1.5 ATR, and leave at market as soon as a 1-minute candle turns against the position (checked either mid-bar or at the bar close). It was built as an entry mode of the bot, with an optional 15-minute trend gate and an optional target at the moving average itself.

**Test.** Python test on 9,210 random fade moments from 2025-01 to 2026-11-12 with a 2018-12 to 2024-12 holdout, then a replay-engine check of the built mode on one NQ window (2025-09-17 to 12-12 tape, 63 trading days, 1 NQ, net of $3.98) with one placebo seed.

**Result.** In Python the plain bracket and every candle-against exit were negative; the moving-average target with an early exit was the only non-negative line and it failed its holdout (4 of 6 years). In the engine window every real variant lost: bracket only -$8.8 a trade (1,932 trades, 69 % wins), bar-close exit -$13.2 (2,434 trades), mid-bar exit at 0.1 ATR -$10.0 (2,899 trades), trend gate -$10.5 (933 trades), while the random placebo made +$8.9 (296 trades).

**Verdict.** Nothing mechanical in this mode passed a test and no candle exit beat the plain bracket; the mode was built but not deployed.

**Replay runs.** Every replay-engine run tied to this idea, computed for this edition: one contract a trade, after $3.98 a round trip, whole trade list. "Windows" is the number of contract periods in the list. See the README for the definitions. The viewer (`index.html`) shows a board and an equity curve for each row.

| Run | Market | Windows | Trades | Wins | Net P&L | $ a trade | Profit factor | Sharpe | Max drawdown | Avg win | Avg loss | Largest win | Largest loss | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1-minute band fade, bracket only, 0.7 ATR target, 1.5 ATR stop | NQ | 1 | 1,932 | 69 % | -$16,919 | -$9 | 0.96 | -1.92 | -$23,018 | +$271 | -$621 | +$351 | -$1,814 | -1.00 |
| Band fade with 15-minute trend gate plus bar-close candle exit | NQ | 1 | 1,147 | 52 % | -$22,635 | -$20 | 0.87 | -3.89 | -$23,634 | +$254 | -$311 | +$391 | -$1,244 | -2.02 |
| Band fade with 15-minute trend gate, bracket only | NQ | 1 | 933 | 68 % | -$9,803 | -$11 | 0.95 | -1.43 | -$18,875 | +$270 | -$611 | +$331 | -$1,574 | -0.73 |
| Band fade, bar-close candle exit, entry bar counted too | NQ | 1 | 2,850 | 45 % | -$51,548 | -$18 | 0.84 | -5.96 | -$53,229 | +$207 | -$200 | +$391 | -$1,574 | -3.27 |
| Band fade, exit when a 1-minute bar closes against the position | NQ | 1 | 2,434 | 53 % | -$32,057 | -$13 | 0.91 | -3.64 | -$35,018 | +$256 | -$312 | +$391 | -$1,554 | -1.91 |
| Band fade, mid-bar candle exit at 0.1 ATR against | NQ | 1 | 2,899 | 45 % | -$29,023 | -$10 | 0.90 | -4.12 | -$32,026 | +$200 | -$181 | +$396 | -$1,574 | -2.13 |
| Band fade, mid-bar candle exit, entry bar counted too | NQ | 1 | 3,515 | 14 % | -$38,875 | -$11 | 0.67 | -13.46 | -$39,489 | +$164 | -$40 | +$336 | -$474 | -9.27 |
| Band fade, moving-average target plus bar-close candle exit | NQ | 1 | 2,205 | 44 % | -$22,881 | -$10 | 0.94 | -2.32 | -$32,908 | +$352 | -$292 | +$1,686 | -$1,574 | -1.20 |
| Band fade, target at the moving average itself | NQ | 1 | 1,580 | 60 % | -$23,323 | -$15 | 0.94 | -1.91 | -$31,462 | +$401 | -$632 | +$1,441 | -$1,764 | -0.99 |
| Random entry and side, same bracket and exits, seed 7 (control) | NQ | 1 | 296 | 71 % | +$2,647 | +$9 | 1.05 | 0.82 | -$7,369 | +$273 | -$635 | +$391 | -$1,179 | +0.41 |


## L0041 · Cancel an armed fade after a run or with little room

*gate · NQ; MES; M2K · 1-min · closed: no edge · 2026-11*

![Cancel rule: skip an armed fade when price has already run part of the way to its target](../charts/L0041.svg)

**Idea.** On a volume-pace fade rule, drop an armed fade if price has already run part of the target distance from the armed price, or if the room left to the average is less than the target.

**Test.** 8,043 trigger fires of the volume-pace fade rule on NQ 2025-01 to 2026-09 in scope, plus NQ 2019-2024, MES and M2K.

**Result.** Rule A: 0 of 8; the fires it would drop (42 % of them) were no worse (-$1.13 against -$1.25). Rule B gaps of +$1.08, +$0.69 and -$0.98 were all inside their margins. Only fires after price is through the average were bad (-$8.69 on 93), and that did not repeat on M2K.

**Verdict.** Neither rule is supported.

## L0042 · Fade the rejection of the 2 or 3 ATR band edge (no volume-pace condition)

*entry · NQ; MES; M2K · 1-min · closed: no edge · 2026-11*

*As reported, not re-verified: 5,318 trades · 71 % wins*

![Band-edge fade: sell when price touches the 2 ATR band and the candle turns back](../charts/L0042.svg)

**Idea.** Fade when price reaches the 2 or 3 ATR band and rejects it: back inside by 0.25 to 0.5 ATR, a rejection candle with a wick, or a touch followed by the forming candle turning.

**Test.** Regular-hours NQ 2025-01 to 2026-09 with a scalp bracket and a stop past the extreme; NQ 2019-2024, MES and M2K.

**Result.** 0 of 16. Least bad was the 2 ATR touch plus candle turn at -$0.38 a micro (5,318 trades, 71 % wins); rejection candles -$1.26 to -$1.71; NQ 2019-2024 -$0.50 to -$0.52; MES and M2K negative in every cell.

**Verdict.** Fail; waiting for a finished rejection is worse than the candle turn at the touch.

## L0043 · Fades inside versus past 1.5 ATR

*gate · NQ; MES; M2K · 1-min · closed: no edge · 2026-11*

![Fade by distance: a turn 1.5 to 2.0 ATR from the average against one 1.0 to 1.5 ATR out](../charts/L0043.svg)

**Idea.** Are fades taken 1.0 to 1.5 ATR from the average worse than those taken 1.5 to 2.0 ATR out?

**Zones.** Not a higher-timeframe price zone. Here the zone is a distance from a moving average, measured in ATR (average true range), so it moves with price. [How zones are built](../zones.md)

**Test.** Mechanical candle-turn signals by distance on NQ 2025-26 and 2019-2024, MES and M2K.

**Result.** NQ 2025-26: -$0.67 inside against -$1.37 past 1.5 (gap inside its margin); 2019-2024 -$1.00 against -$1.12; M2K equal.

**Verdict.** The inner half of the zone is not worse mechanically.

## L0044 · Failed-breakout fades, overnight ranges, NQ-ES divergence

*entry · NQ; ES; MNQ · 5-min and overnight · closed: no edge · 2026-11*

*As reported, not re-verified: 532 trades*

![Failed-breakout fade: sell when price breaks the 20-bar high and falls back under it](../charts/L0044.svg)

**Idea.** Invert the breakout: fade failed 20-bar or opening-range breaks; fade failed breaks of the evening range; follow or fade the London break; revert the NQ-against-ES overnight spread; a London RSI-divergence long.

**Test.** Pre-stated, 2019-2026, per MNQ; 21 cells in the group.

**Result.** Failed-breakout fade 0 of 4 (slow days least bad at -$0.18, fast -$4.88). Evening range fade -$1.98 (0 of 8 years); London break -$1.25 / +$0.17 followed, -$1.80 faded. Overnight divergence -$6.67 and -$14.38, negative before costs. London divergence 532 trades, -$4.55 at 1R.

**Verdict.** 0 passes; overnight divergence continues rather than reverts.

## L0045 · First fade signal versus same-direction repeats

*gate · NQ; MNQ · 1-min · closed: no edge · 2026-11*

![First signal only: take the first fade signal in a direction and skip the repeats](../charts/L0045.svg)

**Idea.** Take only the first fade signal in a direction and skip the repeats (or skip signals 3 to 10 minutes after the previous one).

**Test.** Pre-stated test on NQ replica signals 2025-01 to 2026-09, all hours and the regular-hours scope.

**Result.** All hours: first -$2.28 against repeats -$2.07 a contract; regular-hours scope: -$1.58 against -$1.50 with the halves disagreeing.

**Verdict.** Neither a first-signal-only setting nor the run number is supported.

## L0046 · Mechanical band fades and joins

*entry · NQ; MNQ; ES · 1-min band, tick fills · closed: costs eat the edge · 2026-11*

![Band fade: sell the first touch of a band 1.0 to 1.75 ATR above the volume-weighted average](../charts/L0046.svg)

**Idea.** Automate a set of discretionary scalping rules: fade the first touch 1.0 to 1.75 average true ranges from the 1-minute volume-weighted average, or join a fresh extreme, with the rule set's own brackets; then triggers shaped like the manual entries themselves (fade after a bounce and similar).

**Zones.** Not a higher-timeframe price zone. Here the zone is a distance from a moving average, measured in ATR (average true range), so it moves with price. [How zones are built](../zones.md)

**Test.** NQ ticks 2023-01 to 2026-11-05 with four exit packages and 20 placebo seeds; entry-shaped triggers discovered on 2023-24 and judged on 2025-26 and ES.

**Result.** Gross about zero, net -$1.1 to -$2.6 a trade, 0 of 24 arms pass. Entry-shaped triggers: 0 of 98 lines positive net, no better than random fades inside the zone.

**Verdict.** The rules and the tape shape are not the edge; a full bot built from these rules is closed.

## L0047 · Mechanical band rules on ES, RTY and YM micros

*market · ES; RTY; YM; NQ · 1-min band, tick fills · closed: costs eat the edge · 2026-11*

*As reported, not re-verified: 205,000 trades*

**Idea.** Run a set of mechanical band fades and joins, written down from the author's discretionary playbook, on the other index micro futures to see whether any is better than NQ.

**Test.** 2023-01 to 2025-12-18, about 730 days and about 205,000 trades per symbol, 40 arms.

**Result.** Net a trade: NQ -$1.61, RTY -$1.90, YM -$1.98, ES -$2.69; gross about zero everywhere; 0 of 40 arms positive in both halves on any symbol. Cost is 9 percent of the 1-minute average true range on NQ against 25 to 29 percent on the others.

**Verdict.** NQ is the least bad; do not move the band rules to other index symbols.

## L0048 · Mechanical fade after a small bar closing at the extreme

*entry · NQ · 1-min and 3-min · closed: no edge · 2026-11 · bar or data study*

![Mechanical fade: sell after a small bar closes at the high of a stretch above the average](../charts/L0048.svg)

**Idea.** Fade a stretch from the 21-bar volume-weighted average when the last closed bar is small and closed at the stretched extreme, optionally entering only once the new bar ticks the fade way, with the trend filter and the entry-bar exit as options.

**Test.** NQ 1-minute bars 2023-01 to 2026-09 with a 0.7 ATR target, 1.0 ATR stop, 3-bar clock and costs of $1.04 plus one tick; a 3-minute version walked on 1-minute bars.

**Result.** The control fade lost $1.99 a trade (n about 45,000); the small-bar-at-extreme filter lost $1.46 (n 11,500, every year negative); the tick entry and the cut exit added nothing and the reversal candle lost $1.86. The 3-minute version lost $1.48 to $2.71 with no positive year.

**Verdict.** Fail; the filters lift the gross result to about zero before costs.

## L0049 · Mechanical pullback fade: pace, bounce, candle filters

*entry · NQ; MNQ · 1-min zone, 15-min trend · closed: no edge · 2026-11*

*As reported, not re-verified: 11,199 trades*

![Mechanical pullback fade: buy the first touch of a zone 1.5 to 2 ATR back, with the 15-minute trend](../charts/L0049.svg)

**Idea.** Automate 'fade a 1.5 to 2 ATR pullback with the 15-minute trend': enter on the first touch of the zone, or after a bounce of 0.25 to 1.0 ATR off the extreme, or on a candle shape (reversal, engulfing, hammer), filtered by volume pace and swing features.

**Test.** NQ ticks 2025-01 to 2026-11-12 (455 days): 23,170 first-touch triggers, bounce triggers and 58,704 one-minute closes in the fade zone, split 2025 against 2026.

**Result.** First touch with the trend lost $1.19 per MNQ (11,199 trades) and against it $2.00; buy-the-bounce was worse (-$2.0 to -$3.1); every candle-shape cell lost $0.9 to $4.9 and hammers were the worst. Pace, swing and candle features showed nothing consistent across the two years, and a candle-against exit hurt mechanically.

**Verdict.** No mechanical edge; the author's own fades differ by entering after the turn, which simple rules do not capture.

## L0050 · Plain fade on tick bars and other zone timeframes

*entry · NQ; ES; YM; RTY; MES; M2K · Tick bars; 1 to 15-min zones with 1 to 5-min trigger candles · closed: no edge · 2026-11 · bar or data study*

![Plain fade: sell when a trigger candle closes back toward the average after a stretch away from it](../charts/L0050.svg)

**Idea.** Rebuild the plain fade rule on tick bars instead of 1-minute bars, and separately try every pairing of a zone timeframe (1, 2, 3, 5 or 15 minutes) with a trigger candle (1 to 5 minutes) closing back toward the average.

**Zones.** Not a higher-timeframe price zone. Here the zone is a distance from a moving average, measured in ATR (average true range), so it moves with price. [How zones are built](../zones.md)

**Test.** 9 tick-bar candidates on NQ 2025-26 with checks on NQ 2019-24, MES and M2K; a pre-stated grid of 160 cells on NQ, ES, YM and RTY ticks from 2018-10.

**Result.** 0 of 9 tick-bar versions beat the 1-minute rule (-$0.80 to -$1.38 against -$0.97 per micro). All 160 grid cells were negative: NQ -$7.5 to -$41 a full contract, ES -$26 to -$48, YM -$8 to -$20, RTY -$12 to -$22, and slower zones were worse.

**Verdict.** The bar type and timeframe do not change the rule's expectancy.

## L0051 · Prior leg reaching the 2 ATR band as a predictor

*study · NQ; ES; RTY; MES · 1-min bands, 1-second samples · closed: no edge · 2026-11*

**Idea.** Use whether the previous stretch from the 1-minute volume-weighted average reached 2 ATR to decide whether to fade the current stretch early or wait for 2 ATR.

**Test.** 6,109 legs over 383 NQ sessions 2025-01 to 2026-09, repeated on NQ 2019-2024, ES and RTY; six fade cells.

**Result.** 45 % of legs that reach 1 ATR go on to 2 ATR whatever the prior leg did (+2.1 points after a prior hit, inside the margin). A same-side prior hit makes it about 3.7 points less likely, confirmed on older data. Fade results by prior leg: 0 of 6 cells; first-touch fades at 1.0, 1.5 and 2.0 ATR are not profitable.

**Verdict.** Reaching 2 ATR does not persist from leg to leg; do not use the last leg as a reason to wait or to fade early.

## L0052 · RTY 15-minute fade (lead from an inverse-rule sweep)

*entry · RTY; NQ; ES; YM · 15-min · closed: did not hold out of sample · 2026-11*

*As reported, not re-verified: 649 trades*

**Idea.** A 15-minute fade on the Russell future that surfaced as a lead during a sweep of inverted rules.

**Test.** RTY ticks to May 2026 (649 trades), then replication on NQ, ES and YM and on the micro contract after the tick data ended.

**Result.** RTY +$30.91 a trade, t 1.80, beating 19 to 20 of 20 controls. It fails on NQ, ES and YM (0 of 3 positive in both halves) and made -$3.6 a trade on 13 micro trades after the tick data ended.

**Verdict.** Dropped; no replication, no forward watch.

## L0053 · Shelf life of a fade signal, and what invalidates it

*study · NQ; MES; M2K · 1-min, up to 10 bars late · closed: no edge · 2026-11*

**Idea.** How many bars is a fade signal good for, and does anything in price or pace in the first 30 to 60 seconds after it (pushed further, bounced, setup no longer showing, no pace yet, blocks against) say to skip or get out?

**Test.** 8,997 NQ signals 2025-26 and 34,468 from 2019-2024 entered 0 to 10 bars late; a screen of 15 readings at two times with fresh-entry and held-trade outcomes.

**Result.** Entries 0, 1, 2, 3, 5 and 10 bars late made -$0.97, -$0.69, -$0.71, -$1.00, -$1.66 and -$1.12 a micro with target reached 70 % at every lag. The invalidation screen scored 0 of 30, and every exit-on-a-reading value was negative (-$0.3 to -$4.1).

**Verdict.** No measurable shelf life and nothing after the signal changes the odds in time to act.

## L0054 · Stretch-band fade back to the volume-weighted average

*entry · NQ; ES; YM; RTY · 1, 3 and 5-min bands · closed: no edge · 2026-11*

![Stretch-band fade: sell the first close beyond an ATR band above the 21-bar volume-weighted average, exit at the average](../charts/L0054.svg)

**Idea.** Fade the first close beyond 2, 2.5 or 3 ATR from the 21-bar volume-weighted average back to the average; variants with re-entry, a wick rejection, or a multi-bar failed breakout past 3 ATR.

**Test.** NQ and ES 1, 3 and 5-minute bands with 20 matched seeds; 48 wick cells; failed-breakout arms on four markets.

**Result.** Negative in every frame and regime, worse at bigger distances (3-minute at 3 ATR NQ -$106 / -$65 a trade) and with ATR expanded. Wick-rejection fades lose in all 48 cells and the wick does not raise the reach rate against random bars. Failed-breakout fades: no arm qualifies.

**Verdict.** Index futures do not revert to a short volume-weighted average after costs; the stretch says which way not to trade.

## L0055 · Fade fire, then enter at the 2-ATR band (wait, wick)

*entry · MNQ; ES; RTY · 1-min · closed: no edge · 2026-12*

![Delayed fade: after the fade rule fires, wait and sell with a limit at the band 2 ATR above the average](../charts/L0055.svg)

**Idea.** After a volume-pace fade rule fires, do not enter at once: wait for price to reach the band 2 ATR from the 1-minute average and enter there with a limit, or after a candle wicks away from the band, or only when a reversal signal accompanies the wick (failed second push, ES non-confirmation, absorption, volume climax, exhausted pace, squeeze, a level).

**Test.** Replica fires of the fade rule in regular hours, 21,058 in 2019-24 and 5,004 in 2025-26, against random entries; the one lead re-tested out of sample on ES and RTY ticks 2019-26.

**Result.** The band limit lost $1.64 plus or minus 0.21 in 2019-24 and about $1 in 2025-26, because fires that reach the band are the bad ones and the good ones never get there. The wick entry lost $0.79 and $1.30. Of seven reversal signals none passed; the volume-climax wick (+$0.48 and +$1.03) failed its out-of-sample bar (pooled -$0.19 plus or minus 0.73 on ES and RTY).

**Verdict.** Fail in every form; the volume climax is shelved as a weak tilt.

## L0056 · Snap-back join after a deep stretch

*entry · MNQ · 1-min · closed: no edge · 2026-12*

![Snap-back join: after a plunge far below the average, buy once price is part of the way back and still recovering](../charts/L0056.svg)

**Idea.** When price has been 3 ATR or more from the 1-minute average within 10 minutes and has come back to 1.0 to 1.75 ATR with the last 60 seconds moving 0.3 ATR toward the average, join the snap back.

**Test.** MNQ replica 2019-24 (6,712 trades) and 2025-26 (2,305 trades) against random entries.

**Result.** The primary version lost $1.47 plus or minus 0.32 in 2019-24 and $2.59 plus or minus 0.89 in 2025-26, every year negative. A shallower version (2 to 3 ATR out) lost $0.93 and made +$0.15, 1.5 standard errors over random in 2025-26.

**Verdict.** Fail; the shallower version is a weak lead only.

## L0057 · Volume-weighted average bounce after a fade completes

*entry · MNQ · 1-min · closed: no edge · 2026-12*

*As reported, not re-verified: 15,127 trades*

![Bounce off the average: after a stretch away and a return to the average, buy back in the direction of the stretch](../charts/L0057.svg)

**Idea.** After a bar closes 1 ATR or more from the 1-minute volume-weighted average and price then returns to within 0.1 ATR of the average, enter back in the direction of the original stretch; a variant requires a 2 ATR stretch and a volume-pace trigger after the touch.

**Test.** MNQ ticks in regular hours with ATR 14 or more, the bracket of a volume-pace fade rule, 2019-24 and 2025-26, against random entries in the same half hour.

**Result.** The bounce lost $0.92 plus or minus 0.22 on 15,127 trades in 2019-24 (random -$1.08) and made +$0.11 plus or minus 0.62 on 5,459 in 2025-26. The 2 ATR plus pace version lost $1.11 and $1.22, equal to random.

**Verdict.** Fail in both forms.
