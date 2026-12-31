# Strategy Ledger: 470 trading ideas, tested and ranked

Last updated in December 2026.

I have been building and testing trading strategies since 2021. Until 2025 I wrote all the code by hand; since then I have worked with AI coding assistants. I also built and maintain [ZenBot Stock Scanner](https://www.zenbotscanner.com/), a real-time stock scanner for day and swing traders.

The ideas here are intraday and daily, mostly on US index futures (NQ, ES and their micros) and index ETFs. This repository ranks 470 of them from 5 (strong) to 0 (dead), using tests recorded in 2026. 324 rejected ideas have a full entry with the idea, the test, the result and the reason. The rest have a short summary without their rules. Nothing here is advice.

## What is in here

For charts, filters and profit curves, open the [live viewer](https://futures-algo-strategies.github.io/strategy-ledger/). To use it offline, press Code, then Download ZIP, unpack it and open [`index.html`](index.html) in a browser. The same content as files:

- [`RANKING.md`](RANKING.md): all 470 ideas, from strong to dead. The best place to start.
- [`what-survived.md`](what-survived.md): the rules that passed or came close, and how they did when followed forward.
- [`needs-development.md`](needs-development.md): promising ideas that are not proven, with what would settle each.
- [`ledger/`](ledger/): the 324 full entries for rejected ideas, by family.
- [`summaries.md`](summaries.md): short notes on the ideas without a full entry.
- [`zones.md`](zones.md): what a price zone is here and how it is built.
- [`zentrend.md`](zentrend.md): ZenTrend, my open-source trend indicator, with the formula and what the tests found.
- [`checker/`](checker/): a script that looks for common back-test mistakes in your own trade list.

## Why the 324 full entries were closed

| Why it was closed | Ideas | Share |
|---|---|---|
| no edge | 224 | 69% |
| costs eat the edge | 27 | 8% |
| one market regime only | 22 | 7% |
| did not hold out of sample | 22 | 7% |
| data or code error | 20 | 6% |
| depends on a few outlier days | 9 | 3% |

16 of the 324 are retractions: results that first passed and were withdrawn after a flaw was found.

| Family | Ideas |
|---|---|
| Levels and zones | 46 |
| Candles and bar patterns | 42 |
| Fades and mean reversion | 34 |
| Published and outside methods | 34 |
| Order flow and depth | 33 |
| Signed tape flow | 31 |
| Regime and day-type filters | 30 |
| Trend and breakout | 23 |
| Exits and trade management | 23 |
| Inverting losers | 14 |
| Other markets | 6 |
| Options | 5 |
| Models | 3 |

| Kind | Ideas |
|---|---|
| entry | 195 |
| gate | 57 |
| study | 41 |
| exit | 19 |
| sizing | 5 |
| market | 3 |
| model | 3 |
| book | 1 |

## How ideas were tested

- **The test is written down first.** The rule, the data, the costs and the pass bar are fixed in the script's header, and the file is hashed before the first run. A rule is never changed after its result is seen; a change is a new test.
- **The pass bar.** A multi-year mean above zero by at least two standard errors, and the most recent years not negative. A new rule needs a t-statistic of about 2.5.
- **Controls.** A result is compared with the same trades at random times, and where it fits, with matched days that did not signal.
- **Costs are in.** Commission and a realistic fill are part of every result.
- **A tick replay engine is the arbiter.** Quick bar simulations of stops, targets and trailing exits flatter almost everything; a result counts when the replay engine agrees.
- **Forward before money.** A rule that passes is frozen and followed on a simulated account before any verdict.

## Five lessons

1. **Quick simulations flatter everything.** Bar-level studies of exits kept showing gains that vanished on tick replay.
2. **Bugs look like edges.** The best-looking results were the first place to look for a bug. Six common ones are reproduced on made-up data in [`demos/`](demos/).
3. **Filters do not rescue an entry with no edge.** Most gates and exits tested were nulls, and the ones chosen after seeing results failed on held-back data.
4. **Inverting a loser does not make a winner.** The losses were costs and entry-timing noise, not a signal pointing the wrong way.
5. **What survives is dull and was written down first.**

Examples: lesson 2: L0152, L0076, L0060; lesson 3: L0081; lesson 4: L0276, L0275.

## Reading an entry

Each entry has an id, a name, a family, a kind (entry, gate, exit, study, sizing, market, model), the instruments and timeframe, a status (closed or retracted), the reason it was closed, and four short texts: idea, test, result, verdict. Dates are the month of the last work on the idea.

Units: futures results are dollars per contract per trade after commission (NQ is $20 a point, MNQ $2 a point), or R, the result as a multiple of the stop. t is the t-statistic.

As-reported columns: `test_method` says how the idea was tested where the notes say so (replay engine, bar or data study, early quick simulation, or not stated). `reported_trades` and `reported_win_pct` are copied from the result text and are filled only where that text gives exactly one such figure. They are blank for most entries, they mean different things in different entries (a full back-test in one, a forward sample in another), and none of them was re-computed for this edition. Read the result text before using them.

Replay runs: 28 ideas carry a table of every replay-engine run tied to them (1224 rows, one per run and market), computed for this edition from the trade lists the runs left behind. Each row has net profit, win rate, dollars a trade, profit factor, Sharpe (daily, annualised, days without a trade counted as zero), max drawdown and t, and in the viewer a board and an equity curve with one point a month. Everything is one contract a trade after $3.98 a round trip, over the run's trade list. Trades held across a weekday that is missing from the price data are left out, winners and losers alike, because the replay could not see the exit in time (this rule was added after a first look at the numbers, when one such gap produced a false win of about $25,800). The surviving rules' back-tests use the same filter. No headline variant was picked: every run that could be tied to the idea is shown, whatever it showed, and the method was written down before any number was computed. Rows tagged control are random-entry or placebo arms. Rows tagged base rule are the unchanged rule that a gate or an exit was applied to; where the gate or exit was applied outside the engine, the base rule and its controls are all there is to show. "Windows" is the number of contract periods in the list; a low count means only part of the run survived. Runs the notes mark as void are left out. So are the unchanged runs of rules that are still followed, and for variants of those rules the time in trade and the long and short split are hidden. A positive row on a closed idea is not a contradiction: most of these were closed because a random-entry control with the same exits did as well, or because the result did not survive costs or a held-out period. The entry's own text says which. The same figures are in [`engine-cards.csv`](engine-cards.csv). Ideas without a table were tested as bar or data studies, or their engine runs were not kept in a form that could be tied back to them.

Charts: 232 entries carry a small chart of the setup with the entry, the exit where the idea states one, and the levels marked. Every chart is a drawn schematic of how the setup is meant to work, not market data and not a real trade. Hollow candles closed up and solid candles closed down. The tested result is printed in the corner.

Strategies still in use: they appear in the ranking by general name with a short summary, and tests that would say much about them are left out.

Files: [`index.html`](index.html) is a browsable viewer of everything here; [`RANKING.md`](RANKING.md) and [`ranking.csv`](ranking.csv) hold the ranking; [`summaries.md`](summaries.md) holds the short notes on ideas without a full entry; [`needs-development.md`](needs-development.md) lists promising ideas that are not proven, with what would settle each; [`zones.md`](zones.md) explains what a price zone is here and how it is built; [`zentrend.md`](zentrend.md) explains ZenTrend, my open-source trend indicator; [`what-survived.md`](what-survived.md) compares back-test and forward results; [`ledger.csv`](ledger.csv) and [`ledger/`](ledger/) hold the full entries; [`engine-cards.csv`](engine-cards.csv) holds the replay stats; [`charts/`](charts/) holds the chart images; [`checker/`](checker/), [`demos/`](demos/) and [`examples/`](examples/) hold the code.

## Caveats

- **Entries were extracted from research notes by AI reading agents** and spot-checked. Not every entry was re-read against its source.
- **30 entries date from May to July 2026** and were scored with quick Python simulations that were never re-checked in the replay engine. They are flagged `early_quick_sim` and are weaker evidence.
- **One idea can appear as several entries**, one per study.
- **Nothing here can be reproduced from this repository.** It holds no market data and no engine. The numbers come from my own data and code.
- **Closed means it failed this test.** It does not mean the idea can never work in another form, market or period.
- **Where an entry tests a published method**, the result is for the method as implemented here. A failed replication is not proof that the original is wrong.

## What is left out

The rules still being followed, and leads that are not settled, are named in general terms with their level and no rules or settings. The "Needs development" page adds what is missing for some of them. Not listed at all: prediction-market work, studies of my own discretionary trading, tests of specific commercial products, ideas whose testing was never finished, and rejected tests that would describe a rule still in use. Their absence does not mean nothing worked.

## Check your own trades

    pip install numpy pandas
    python checker/check_trades.py trades.csv --cost 1.5 --bars bars.csv --tried 40

`trades.csv` needs `entry_time, exit_time, side, entry_price, exit_price`. `bars.csv` needs `time, close` and is only used for the random-entry test. `--cost` is one round trip in price points. `--tried` is how many versions you tested before keeping this one.

| Check | Question |
|---|---|
| Costs | Does it survive your cost, and twice your cost? |
| Luck | Is t high enough for the number of versions you tried? Trades on one day count as one draw. |
| Periods | Does it work in both halves and in most years? |
| Big days | Is anything left without the ten best days? |
| Random entries | Do the same trades on random days, at the same time of day, do as well? |
| Price check | Are your fills better than the market price at that moment? |

To try it without data: `python checker/make_sample.py` writes a trade list with no edge, one with a planted edge, and bars for both. Tests: `python checker/test_check_trades.py`.

A clean report is not proof. The tool sees only the trades you give it. It cannot see a rule that was changed after its result was known. Freeze the rule and test it on new data.

## Six bugs that look like an edge

Each program runs the same rule twice, with the bug and without it, on prices that have no edge.

| Program | The bug |
|---|---|
| [`demos/demo1_session_open_lookahead.py`](demos/demo1_session_open_lookahead.py) | Using today's open before the market has opened |
| [`demos/demo2_bar_join_wrong_side.py`](demos/demo2_bar_join_wrong_side.py) | Reading a longer bar before it has closed |
| [`demos/demo3_stop_filled_through_a_gap.py`](demos/demo3_stop_filled_through_a_gap.py) | Filling every stop exactly at the stop price |
| [`demos/demo4_limit_order_fills_too_easily.py`](demos/demo4_limit_order_fills_too_easily.py) | Counting a limit order as filled when its price is only touched |
| [`demos/demo5_futures_roll_jump.py`](demos/demo5_futures_roll_jump.py) | Earning the price jump between two futures contracts |
| [`demos/demo6_best_of_many.py`](demos/demo6_best_of_many.py) | Reporting the best of many tries |

## A worked example

[`examples/first_day_of_month.py`](examples/first_day_of_month.py) takes a well-known published idea, buying stocks for the first trading day of the month, from a price file to a verdict. On SPY from 1993 to 2015 it passes: +0.23 % a trade after costs, t 2.9, better than 99 % of random entries. From 2016 to 2026 it made +0.13 %, t 1.5, better than 82 % of random entries, and nothing is left without its ten best days. An idea can be real in the years it was found in and still not be worth trading now. Bring your own daily file to repeat it.

## Build on this

Please do. Clone or fork the repository, take a promising idea further, or use a closed one as the starting point for your own strategy. The licence allows it, also commercially, with credit.

If you test something, share what you found, good or bad: [open an issue](https://github.com/futures-algo-strategies/strategy-ledger/issues). Useful things to include:

- the id of the idea (for example L0008 or R005)
- the market, the bar size and the dates you tested
- the costs you used
- the number of trades and the average result per trade
- anything you changed from the version described here

Questions about an idea, and entries you think were closed unfairly, are welcome there too. Fixes to the code in [`checker/`](checker/), [`demos/`](demos/) and [`examples/`](examples/) can come as a pull request.

## Licence

Code in [`checker/`](checker/), [`demos/`](demos/) and [`examples/`](examples/): MIT. Text, data and charts: CC BY 4.0, credit "Strategy Ledger" with a link to this repository. Full terms are in `LICENSE`.
