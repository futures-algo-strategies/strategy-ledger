# What survived, and how it did forward

The ledger lists what failed. This page covers the other side: the rules that passed their tests or came close, and what happened when they were followed forward on a simulated account. It is here because a list of failures alone would give a false picture, and because the forward record is the most useful part of the whole project.

Three things to know before reading it.

- **These rules are given by general name only.** How they work is left out on purpose, because some are still being followed.
- **Everything forward is on a simulated account**, one contract per rule, after commission.
- **Nothing here is advice**, and nothing here is a claim that a rule works. Read the forward section first.

## Back-test against forward

The forward window is 2026-09-08 to 2026-11-27. Rules started on different days inside it, so trade counts are small. Dollars are per trade for one full-size contract after commission (NQ is $20 a point, ES $50).

The last column is the fairest comparison. It takes every stretch of the back-test with the same number of trades as the forward record and says what share of them did worse than the forward record, with both measured in units of the market's daily range at the time. A value near 50 means forward looks like a typical stretch of the back-test. Below about 5 or above about 95 would be unusual. That column was worked out before the tape-gap filter below was added.

The back-test figures in the tables leave out trades held across a weekday that is missing from the price data, winners and losers alike. This touched four rows, by 1 to 23 trades each.

The stacked-averages rule with a second-market filter has a hole in its back-test: mid-March to mid-June 2026 is left out, because the NQ price data for those months was bad. The unfiltered stacked-averages rule includes most of those months, so the two rows cannot be compared directly.

| Rule | Market | Research verdict | Back-test trades | Back-test wins | Back-test $ a trade | Forward trades | Forward wins | Forward $ a trade ± SE | Back-test stretches that did worse |
|---|---|---|---|---|---|---|---|---|---|
| Channel breakout with a prior-day filter | NQ | Passed | 1,956 | 40 % | +$160 | 37 | 32 % | +$59 ±569 | 23 % |
| Channel breakout with a prior-day filter | ES | Passed | 1,973 | 39 % | +$82 | 42 | 43 % | +$247 ±340 | 68 % |
| Volume-oscillator regime short | NQ | Passed | 267 | 39 % | +$580 | 9 | 44 % | +$4,272 ±3,174 | n/a |
| Midday flow day-hold | NQ | Passed | 417 | 51 % | +$364 | 20 | 45 % | +$780 ±962 | 43 % |
| Midday flow day-hold | ES | Passed | 416 | 55 % | +$261 | 20 | 60 % | +$578 ±498 | 57 % |
| Fair-value-gap retrace | NQ | Passed, 2023 on | 2,907 | 42 % | +$55 | 48 | 35 % | +$222 ±342 | 67 % |
| Noise-band intraday momentum | NQ | Passed, 2023 on, bar study | 1,508 | 40 % | +$166 | 37 | 49 % | +$616 ±698 | 68 % |
| Noise-band momentum, slower clock | NQ | Passed, 2023 on, bar study | 1,250 | 43 % | +$210 | 16 | 56 % | +$979 ±1,255 | 53 % |
| Stacked averages with a second-market filter | NQ | Passed, 2023 on, fragile | 1,234 | 42 % | +$124 | 32 | 41 % | +$844 ±1,093 | 92 % |
| Volume-oscillator trend rule | NQ | Passed, thin margin | 1,895 | 44 % | +$67 | 35 | 43 % | -$154 ±446 | 17 % |
| Tight-range failed-breakout short | NQ | Passed, 2023 on | 884 | 51 % | +$54 | 19 | 53 % | -$66 ±365 | 43 % |
| Fast-snap rule | NQ | Passed, 2023 on, thinnest | 1,216 | 47 % | +$23 | 13 | 54 % | +$379 ±231 | 96 % |
| Regression-channel fade, shorter window | NQ | Passed, 2023 on; taken off | 1,023 | 53 % | +$103 | 11 | 27 % | -$1,249 ±673 | n/a |
| Regression-channel fade, longer window | NQ | Missed its bar | 878 | 51 % | +$69 | 13 | 46 % | -$567 ±662 | 12 % |
| Morning flow fade | NQ | Failed its holdout | 399 | 54 % | +$181 | 17 | 65 % | +$805 ±830 | 69 % |
| Morning flow fade with a stop | NQ | Failed its holdout | 399 | 50 % | +$118 | 11 | 54 % | +$976 ±954 | n/a |
| Larry Williams volatility breakout | NQ | Failed its controls, bar study | 984 | 50 % | +$218 | 19 | 47 % | +$1,549 ±1,231 | 96 % |
| Stacked-averages trend rule | NQ | Early leader; taken off | 5,106 | 41 % | +$56 | 153 | 35 % | -$171 ±283 | 18 % |

Back-tests marked "bar study" come from a quick bar-level simulation and are flattering; the rest come from the tick replay engine.

These rows had no back-test trade list in the same form, so only the forward side and the research verdict are shown.

| Rule | Market | Research verdict | Forward trades | Forward wins | Forward $ a trade ± SE |
|---|---|---|---|---|---|
| Moving-average cross trend rule | NQ | Passed (another trader's rule) | 4 | 50 % | +$2,327 ±1,541 |
| Delayed channel-breakout entry | NQ | Passed as an entry variant | 14 | 29 % | +$496 ±1,334 |
| Channel breakout gated by a slower volume oscillator | ES | Passed, 2018 on only | 8 | 62 % | +$1,015 ±734 |
| Channel breakout gated by a slower volume oscillator | NQ | Passed, 2018 on only | 3 | 67 % | -$299 ±1,438 |
| RSI divergence rule | NQ | Passed, 2023 on, weakest | 42 | 38 % | -$54 ±394 |
| Volume-oscillator trend rule, slower bars | NQ | Missed its bar; taken off | 8 | 50 % | -$1,280 ±1,079 |
| Volume-oscillator rule with a size dial | NQ | Untested; taken off | 14 | 43 % | -$1,081 ±746 |
| Failed-breakout rule | NQ | Failed replication | 80 | 36 % | +$33 ±96 |
| Laguerre-RSI dip rule | RTY | Never validated | 35 | 43 % | +$129 ±71 |
| Laguerre-RSI dip rule | YM | Never validated | 34 | 50 % | +$74 ±86 |
| Fast scalp rule | NQ | Never validated | 48 | 46 % | +$130 ±84 |
| Fast scalp rule | ES | Never validated; taken off | 189 | 51 % | +$9 ±12 |
| Stacked-averages trend rule | ES | Early leader; taken off | 161 | 37 % | -$8 ±221 |
| Channel breakout with a prior-day filter | RTY | Withdrawn after an audit; taken off | 5 | 20 % | -$260 ±36 |
| Channel breakout with a prior-day filter | YM | Withdrawn after an audit; taken off | 3 | 0 % | -$551 ±6 |
| Signed tape flow: Disagree | NQ | Closed; taken off | 419 | 50 % | $0 ±63 |
| Signed tape flow: Disagree, delayed entry | NQ | Closed; taken off | 98 | 50 % | -$33 ±88 |
| Signed tape flow: QQQ leads | NQ | Closed; taken off | 118 | 51 % | +$83 ±111 |
| Signed tape flow: Ignored signal | NQ | Closed; taken off | 140 | 45 % | +$47 ±95 |
| Signed tape flow: Ignored signal, delayed entry | NQ | Closed; taken off | 39 | 54 % | +$57 ±148 |
| Signed tape flow: Ignored signal with an oscillator gate | NQ | Chosen after the fact; taken off | 15 | 47 % | -$46 ±131 |
| Thirteen early experiments, pooled | mixed | Never validated; taken off | 945 | 40 % | +$9 |

### A stats board for each rule

Each rule below has the same board for its back-test and for its forward record: net profit, profit factor, win rate, trade count, Sharpe ratio and max drawdown, then the average and largest winning and losing trade, then the equity curve. Everything is in dollars for one contract a trade, after commission.

- **Profit factor** is dollars won divided by dollars lost. 1.00 is break-even.
- **Sharpe** is the average daily result divided by its standard deviation, times the square root of 252. Days with no trade count as zero, which is stricter than counting only the days that traded. It is left blank when fewer than ten days had a trade.
- **Max drawdown** is the largest fall from a peak in the running total, counting closed trades in order. The streaks under it are the longest runs of winning and losing trades.
- **t** is the average trade divided by its standard error, with trades from the same session counted as one cluster. It is left blank under ten trades. A value of 2 or more is the usual bar for "probably not chance", and with this many rows a few would pass it by luck.
- **Equity curves are coarse on purpose.** A back-test curve has one point a month and a forward curve one point a week, so single trades and their dates cannot be read off. Rows with fewer than 30 forward trades get one point a trade instead, numbered and without dates. A curve that short shows what happened and little more: its shape is mostly luck. The thirteen pooled experiments are drawn as one added-up curve. Time in trade and the long and short split are left out.

Read the two sides differently. A back-test comes from years of trades, and the rule was partly chosen on those years. The forward side is the honest one, and it is small: no forward row here reaches a t of 2 in either direction, and a Sharpe ratio on 40 trades is mostly noise.

| Rule | Market | Side | Trades | Wins | Net P&L | $ a trade | Profit factor | Sharpe | Max drawdown | Avg win | Avg loss | Largest win | Largest loss | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Channel breakout with a prior-day filter | NQ | Back-test | 1,956 | 40 % | +$313,165 | +$160 | 1.27 | 1.20 | -$28,748 | +$1,909 | -$988 | +$27,871 | -$8,594 | +3.37 |
| Channel breakout with a prior-day filter | NQ | Forward | 37 | 32 % | +$2,188 | +$59 | 1.06 | 0.21 | -$28,941 | +$3,284 | -$1,489 | +$16,726 | -$3,104 | +0.10 |
| Channel breakout with a prior-day filter | ES | Back-test | 1,973 | 39 % | +$162,310 | +$82 | 1.25 | 1.13 | -$26,744 | +$1,036 | -$532 | +$19,359 | -$3,091 | +3.18 |
| Channel breakout with a prior-day filter | ES | Forward | 42 | 43 % | +$10,383 | +$247 | 1.47 | 1.55 | -$7,624 | +$1,803 | -$920 | +$8,859 | -$2,979 | +0.73 |
| Volume-oscillator regime short | NQ | Back-test | 267 | 39 % | +$154,797 | +$580 | 1.86 | 1.09 | -$14,298 | +$3,186 | -$1,109 | +$16,946 | -$3,324 | +3.13 |
| Volume-oscillator regime short | NQ | Forward | 9 | 44 % | +$38,449 | +$4,272 | 4.00 | n/a | -$7,297 | +$12,817 | -$2,564 | +$18,486 | -$5,314 | n/a |
| Midday flow day-hold | NQ | Back-test | 417 | 51 % | +$151,900 | +$364 | 1.50 | 1.32 | -$31,490 | +$2,172 | -$1,488 | +$14,856 | -$3,594 | +3.03 |
| Midday flow day-hold | NQ | Forward | 20 | 45 % | +$15,600 | +$780 | 1.73 | 1.78 | -$7,216 | +$4,100 | -$1,936 | +$15,921 | -$2,064 | +0.81 |
| Midday flow day-hold | ES | Back-test | 416 | 55 % | +$108,632 | +$261 | 1.59 | 1.49 | -$19,391 | +$1,272 | -$977 | +$7,596 | -$2,029 | +3.43 |
| Midday flow day-hold | ES | Forward | 20 | 60 % | +$11,558 | +$578 | 2.07 | 2.53 | -$2,919 | +$1,860 | -$1,345 | +$7,484 | -$2,016 | +1.16 |
| Fair-value-gap retrace | NQ | Back-test | 2,907 | 42 % | +$159,390 | +$55 | 1.15 | 0.99 | -$27,630 | +$987 | -$618 | +$9,316 | -$3,944 | +2.82 |
| Fair-value-gap retrace | NQ | Forward | 48 | 35 % | +$10,649 | +$222 | 1.24 | 1.72 | -$14,578 | +$3,279 | -$1,455 | +$7,451 | -$4,694 | +0.65 |
| Noise-band intraday momentum | NQ | Back-test | 1,508 | 40 % | +$250,593 | +$166 | 1.35 | 1.25 | -$30,403 | +$1,587 | -$793 | +$37,411 | -$5,399 | +3.50 |
| Noise-band intraday momentum | NQ | Forward | 37 | 49 % | +$22,798 | +$616 | 1.60 | 2.48 | -$12,425 | +$3,389 | -$2,011 | +$18,351 | -$3,799 | +0.88 |
| Noise-band momentum, slower clock | NQ | Back-test | 1,250 | 43 % | +$263,000 | +$210 | 1.44 | 1.39 | -$28,315 | +$1,601 | -$830 | +$35,906 | -$5,399 | +3.91 |
| Noise-band momentum, slower clock | NQ | Forward | 16 | 56 % | +$15,661 | +$979 | 1.90 | 3.48 | -$6,553 | +$3,672 | -$2,484 | +$15,581 | -$3,799 | +0.78 |
| Stacked averages with a second-market filter | NQ | Back-test | 1,234 | 42 % | +$153,284 | +$124 | 1.23 | 1.18 | -$30,576 | +$1,557 | -$919 | +$34,851 | -$6,839 | +2.31 |
| Stacked averages with a second-market filter | NQ | Forward | 32 | 41 % | +$26,998 | +$844 | 1.67 | 2.70 | -$21,320 | +$5,155 | -$2,106 | +$27,586 | -$4,934 | +0.77 |
| Volume-oscillator trend rule | NQ | Back-test | 1,895 | 44 % | +$126,178 | +$67 | 1.16 | 0.79 | -$29,577 | +$1,082 | -$723 | +$10,561 | -$6,024 | +2.25 |
| Volume-oscillator trend rule | NQ | Forward | 35 | 43 % | -$5,394 | -$154 | 0.87 | -0.81 | -$17,753 | +$2,336 | -$2,022 | +$5,726 | -$4,444 | -0.35 |
| Tight-range failed-breakout short | NQ | Back-test | 884 | 51 % | +$47,767 | +$54 | 1.26 | 0.94 | -$12,473 | +$506 | -$419 | +$3,776 | -$1,974 | +2.70 |
| Tight-range failed-breakout short | NQ | Forward | 19 | 53 % | -$1,251 | -$66 | 0.90 | -0.53 | -$7,176 | +$1,163 | -$1,431 | +$1,976 | -$3,709 | -0.18 |
| Fast-snap rule | NQ | Back-test | 1,216 | 47 % | +$27,470 | +$23 | 1.21 | 0.80 | -$8,554 | +$281 | -$206 | +$2,901 | -$2,094 | +2.28 |
| Fast-snap rule | NQ | Forward | 13 | 54 % | +$4,933 | +$379 | 4.44 | 4.87 | -$703 | +$910 | -$239 | +$2,126 | -$389 | +1.65 |
| Regression-channel fade, shorter window | NQ | Back-test | 1,023 | 53 % | +$105,363 | +$103 | 1.29 | 1.01 | -$14,818 | +$876 | -$765 | +$6,311 | -$4,809 | +2.94 |
| Regression-channel fade, shorter window | NQ | Forward | 11 | 27 % | -$13,734 | -$1,249 | 0.34 | n/a | -$13,734 | +$2,348 | -$2,597 | +$3,976 | -$7,254 | -1.85 |
| Regression-channel fade, longer window | NQ | Back-test | 878 | 51 % | +$60,751 | +$69 | 1.18 | 0.68 | -$18,221 | +$894 | -$791 | +$4,141 | -$3,584 | +1.99 |
| Regression-channel fade, longer window | NQ | Forward | 13 | 46 % | -$7,377 | -$567 | 0.58 | -2.42 | -$11,760 | +$1,678 | -$2,492 | +$3,396 | -$3,619 | -0.86 |
| Morning flow fade | NQ | Back-test | 399 | 54 % | +$72,177 | +$181 | 1.28 | 0.83 | -$27,804 | +$1,522 | -$1,370 | +$8,591 | -$7,744 | +1.86 |
| Morning flow fade | NQ | Forward | 17 | 65 % | +$13,687 | +$805 | 1.77 | 2.69 | -$10,685 | +$2,851 | -$2,946 | +$6,426 | -$6,059 | +0.97 |
| Morning flow fade with a stop | NQ | Back-test | 399 | 50 % | +$47,047 | +$118 | 1.19 | 0.59 | -$19,181 | +$1,495 | -$1,280 | +$8,591 | -$2,224 | +1.33 |
| Morning flow fade with a stop | NQ | Forward | 11 | 54 % | +$10,731 | +$976 | 2.06 | 3.76 | -$7,470 | +$3,479 | -$2,029 | +$6,416 | -$2,094 | +1.02 |
| Larry Williams volatility breakout | NQ | Back-test | 984 | 50 % | +$214,604 | +$218 | 1.30 | 1.01 | -$36,700 | +$1,859 | -$1,443 | +$18,831 | -$8,884 | +2.85 |
| Larry Williams volatility breakout | NQ | Forward | 19 | 47 % | +$29,439 | +$1,549 | 2.17 | 3.37 | -$11,780 | +$6,069 | -$2,518 | +$15,131 | -$6,914 | +1.26 |
| Stacked-averages trend rule | NQ | Back-test | 5,106 | 41 % | +$287,548 | +$56 | 1.12 | 0.91 | -$40,821 | +$1,306 | -$826 | +$34,851 | -$6,084 | +2.58 |
| Stacked-averages trend rule | NQ | Forward | 153 | 35 % | -$26,209 | -$171 | 0.85 | -1.28 | -$76,128 | +$2,747 | -$1,763 | +$27,586 | -$4,919 | -0.61 |
| Moving-average cross trend rule | NQ | Forward | 4 | 50 % | +$9,309 | +$2,327 | 4.99 | n/a | -$1,754 | +$5,821 | -$1,166 | +$9,826 | -$1,754 | n/a |
| Delayed channel-breakout entry | NQ | Forward | 14 | 29 % | +$6,944 | +$496 | 1.44 | 0.94 | -$11,969 | +$5,715 | -$1,591 | +$16,686 | -$6,189 | +0.37 |
| Channel breakout gated by a slower volume oscillator | ES | Forward | 8 | 62 % | +$8,118 | +$1,015 | 4.01 | n/a | -$2,645 | +$2,164 | -$900 | +$4,884 | -$1,379 | n/a |
| Channel breakout gated by a slower volume oscillator | NQ | Forward | 3 | 67 % | -$897 | -$299 | 0.76 | n/a | -$3,779 | +$1,441 | -$3,779 | +$1,911 | -$3,779 | n/a |
| RSI divergence rule | NQ | Forward | 42 | 38 % | -$2,252 | -$54 | 0.95 | -0.37 | -$11,627 | +$2,759 | -$1,785 | +$6,991 | -$9,159 | -0.14 |
| Volume-oscillator trend rule, slower bars | NQ | Forward | 8 | 50 % | -$10,237 | -$1,280 | 0.36 | n/a | -$10,978 | +$1,464 | -$4,023 | +$2,361 | -$4,919 | n/a |
| Volume-oscillator rule with a size dial | NQ | Forward | 14 | 43 % | -$15,131 | -$1,081 | 0.37 | n/a | -$15,318 | +$1,455 | -$2,983 | +$5,236 | -$4,444 | -1.45 |
| Failed-breakout rule | NQ | Forward | 80 | 36 % | +$2,647 | +$33 | 1.06 | 1.30 | -$7,646 | +$1,562 | -$836 | +$2,396 | -$1,494 | +0.34 |
| Laguerre-RSI dip rule | RTY | Forward | 35 | 43 % | +$4,521 | +$129 | 2.09 | 4.48 | -$922 | +$578 | -$208 | +$1,296 | -$484 | +1.82 |
| Laguerre-RSI dip rule | YM | Forward | 34 | 50 % | +$2,500 | +$74 | 1.39 | 2.10 | -$1,800 | +$529 | -$382 | +$1,301 | -$794 | +0.86 |
| Fast scalp rule | NQ | Forward | 48 | 46 % | +$6,264 | +$130 | 1.58 | 3.16 | -$2,417 | +$772 | -$412 | +$2,401 | -$1,289 | +1.55 |
| Fast scalp rule | ES | Forward | 189 | 51 % | +$1,748 | +$9 | 1.13 | 1.85 | -$1,509 | +$154 | -$144 | +$871 | -$329 | +0.74 |
| Stacked-averages trend rule | ES | Forward | 161 | 37 % | -$1,266 | -$8 | 0.98 | -0.08 | -$30,304 | +$1,384 | -$813 | +$12,359 | -$2,016 | -0.04 |
| Channel breakout with a prior-day filter | RTY | Forward | 5 | 20 % | -$1,300 | -$260 | 0.06 | n/a | -$1,381 | +$81 | -$345 | +$81 | -$449 | n/a |
| Channel breakout with a prior-day filter | YM | Forward | 3 | 0 % | -$1,652 | -$551 | n/a | n/a | -$1,652 | n/a | -$551 | n/a | -$774 | n/a |
| Signed tape flow: Disagree | NQ | Forward | 419 | 50 % | -$148 | $0 | 1.00 | -0.01 | -$25,122 | +$725 | -$716 | +$4,481 | -$3,884 | -0.01 |
| Signed tape flow: Disagree, delayed entry | NQ | Forward | 98 | 50 % | -$3,220 | -$33 | 0.90 | -1.69 | -$15,688 | +$585 | -$651 | +$2,466 | -$2,309 | -0.37 |
| Signed tape flow: QQQ leads | NQ | Forward | 118 | 51 % | +$9,740 | +$83 | 1.21 | 1.72 | -$10,901 | +$954 | -$819 | +$4,431 | -$2,419 | +0.74 |
| Signed tape flow: Ignored signal | NQ | Forward | 140 | 45 % | +$6,573 | +$47 | 1.13 | 1.14 | -$7,628 | +$895 | -$647 | +$4,966 | -$2,849 | +0.49 |
| Signed tape flow: Ignored signal, delayed entry | NQ | Forward | 39 | 54 % | +$2,235 | +$57 | 1.18 | 1.72 | -$6,028 | +$708 | -$702 | +$1,891 | -$2,229 | +0.39 |
| Signed tape flow: Ignored signal with an oscillator gate | NQ | Forward | 15 | 47 % | -$685 | -$46 | 0.85 | n/a | -$2,318 | +$550 | -$566 | +$1,451 | -$1,889 | -0.35 |
| Thirteen early experiments, pooled | mixed | Forward | 945 | 40 % | +$8,853 | +$9 | 1.14 | 1.63 | -$7,653 | +$194 | -$114 | +$13,381 | -$2,214 | +0.49 |

The equity curves, in dollars for one contract:

**Channel breakout with a prior-day filter (NQ)**: ![Back-test: equity curve, one point a month](charts/S01-bt.svg) ![Forward: equity curve, one point a week](charts/S01-fwd.svg)

**Channel breakout with a prior-day filter (ES)**: ![Back-test: equity curve, one point a month](charts/S02-bt.svg) ![Forward: equity curve, one point a week](charts/S02-fwd.svg)

**Volume-oscillator regime short (NQ)**: ![Back-test: equity curve, one point a month](charts/S03-bt.svg) ![Forward: equity curve, one point a trade, only 9 trades](charts/S03-fwd.svg)

**Midday flow day-hold (NQ)**: ![Back-test: equity curve, one point a month](charts/S04-bt.svg) ![Forward: equity curve, one point a trade, only 20 trades](charts/S04-fwd.svg)

**Midday flow day-hold (ES)**: ![Back-test: equity curve, one point a month](charts/S05-bt.svg) ![Forward: equity curve, one point a trade, only 20 trades](charts/S05-fwd.svg)

**Fair-value-gap retrace (NQ)**: ![Back-test: equity curve, one point a month](charts/S06-bt.svg) ![Forward: equity curve, one point a week](charts/S06-fwd.svg)

**Noise-band intraday momentum (NQ)**: ![Back-test: equity curve, one point a month](charts/S07-bt.svg) ![Forward: equity curve, one point a week](charts/S07-fwd.svg)

**Noise-band momentum, slower clock (NQ)**: ![Back-test: equity curve, one point a month](charts/S08-bt.svg) ![Forward: equity curve, one point a trade, only 16 trades](charts/S08-fwd.svg)

**Stacked averages with a second-market filter (NQ)**: ![Back-test: equity curve, one point a month](charts/S09-bt.svg) ![Forward: equity curve, one point a week](charts/S09-fwd.svg)

**Volume-oscillator trend rule (NQ)**: ![Back-test: equity curve, one point a month](charts/S10-bt.svg) ![Forward: equity curve, one point a week](charts/S10-fwd.svg)

**Tight-range failed-breakout short (NQ)**: ![Back-test: equity curve, one point a month](charts/S11-bt.svg) ![Forward: equity curve, one point a trade, only 19 trades](charts/S11-fwd.svg)

**Fast-snap rule (NQ)**: ![Back-test: equity curve, one point a month](charts/S12-bt.svg) ![Forward: equity curve, one point a trade, only 13 trades](charts/S12-fwd.svg)

**Regression-channel fade, shorter window (NQ)**: ![Back-test: equity curve, one point a month](charts/S13-bt.svg) ![Forward: equity curve, one point a trade, only 11 trades](charts/S13-fwd.svg)

**Regression-channel fade, longer window (NQ)**: ![Back-test: equity curve, one point a month](charts/S14-bt.svg) ![Forward: equity curve, one point a trade, only 13 trades](charts/S14-fwd.svg)

**Morning flow fade (NQ)**: ![Back-test: equity curve, one point a month](charts/S15-bt.svg) ![Forward: equity curve, one point a trade, only 17 trades](charts/S15-fwd.svg)

**Morning flow fade with a stop (NQ)**: ![Back-test: equity curve, one point a month](charts/S16-bt.svg) ![Forward: equity curve, one point a trade, only 11 trades](charts/S16-fwd.svg)

**Larry Williams volatility breakout (NQ)**: ![Back-test: equity curve, one point a month](charts/S17-bt.svg) ![Forward: equity curve, one point a trade, only 19 trades](charts/S17-fwd.svg)

**Stacked-averages trend rule (NQ)**: ![Back-test: equity curve, one point a month](charts/S18-bt.svg) ![Forward: equity curve, one point a week](charts/S18-fwd.svg)

**Moving-average cross trend rule (NQ)**: ![Forward: equity curve, one point a trade, only 4 trades](charts/S19-fwd.svg)

**Delayed channel-breakout entry (NQ)**: ![Forward: equity curve, one point a trade, only 14 trades](charts/S20-fwd.svg)

**Channel breakout gated by a slower volume oscillator (ES)**: ![Forward: equity curve, one point a trade, only 8 trades](charts/S21-fwd.svg)

**Channel breakout gated by a slower volume oscillator (NQ)**: ![Forward: equity curve, one point a trade, only 3 trades](charts/S22-fwd.svg)

**RSI divergence rule (NQ)**: ![Forward: equity curve, one point a week](charts/S23-fwd.svg)

**Volume-oscillator trend rule, slower bars (NQ)**: ![Forward: equity curve, one point a trade, only 8 trades](charts/S24-fwd.svg)

**Volume-oscillator rule with a size dial (NQ)**: ![Forward: equity curve, one point a trade, only 14 trades](charts/S25-fwd.svg)

**Failed-breakout rule (NQ)**: ![Forward: equity curve, one point a week](charts/S26-fwd.svg)

**Laguerre-RSI dip rule (RTY)**: ![Forward: equity curve, one point a week](charts/S27-fwd.svg)

**Laguerre-RSI dip rule (YM)**: ![Forward: equity curve, one point a week](charts/S28-fwd.svg)

**Fast scalp rule (NQ)**: ![Forward: equity curve, one point a week](charts/S29-fwd.svg)

**Fast scalp rule (ES)**: ![Forward: equity curve, one point a week](charts/S30-fwd.svg)

**Stacked-averages trend rule (ES)**: ![Forward: equity curve, one point a week](charts/S31-fwd.svg)

**Channel breakout with a prior-day filter (RTY)**: ![Forward: equity curve, one point a trade, only 5 trades](charts/S32-fwd.svg)

**Channel breakout with a prior-day filter (YM)**: ![Forward: equity curve, one point a trade, only 3 trades](charts/S33-fwd.svg)

**Signed tape flow: Disagree (NQ)**: ![Forward: equity curve, one point a week](charts/S34-fwd.svg)

**Signed tape flow: Disagree, delayed entry (NQ)**: ![Forward: equity curve, one point a week](charts/S35-fwd.svg)

**Signed tape flow: QQQ leads (NQ)**: ![Forward: equity curve, one point a week](charts/S36-fwd.svg)

**Signed tape flow: Ignored signal (NQ)**: ![Forward: equity curve, one point a week](charts/S37-fwd.svg)

**Signed tape flow: Ignored signal, delayed entry (NQ)**: ![Forward: equity curve, one point a week](charts/S38-fwd.svg)

**Signed tape flow: Ignored signal with an oscillator gate (NQ)**: ![Forward: equity curve, one point a trade, only 15 trades](charts/S39-fwd.svg)

**Thirteen early experiments, pooled (mixed)**: ![Forward: thirteen rules added together, one point a week](charts/S40-fwd.svg)

### What the forward record says

1. **No rule can be told apart from zero yet.** Of 47 rule-and-market records with at least eight forward trades, two had a t-statistic of 2 or more in either direction. About 2.4 would be expected by chance alone, and both were early experiments that were taken off.
2. **Forward mostly looks like the back-test, which is not the same as confirming it.** 13 of the 15 rules that could be ranked sit inside the range of their own back-test. The two outside were on the high side, and one of those two had failed its research.
3. **The dollars are the market, not the rules.** Forward dollars per trade are far above the back-test figures in the table. In November the market's daily range was about 2.3 times its 2023 to 2026 norm, and NQ fell about 20 % in 37 sessions, which happened in under 1 % of such windows since 2019. Short trades made more than the whole forward profit and long trades lost. Fifteen trades out of 963 made about 90 % of the total. Without each rule's best two trades the total was negative.
4. **Many rules are a few bets.** The rules that ran for the whole of November behaved like about three independent positions. On one day five of them went short within ten minutes of each other.
5. **Rules that failed research did about as well as rules that passed.** Per trade, in units of the daily range, the rules that passed made +0.054 ±0.038 and the rules that failed or were never validated made +0.013 ±0.007. The difference is +0.041 ±0.038, about one standard error.
6. **Reading one rule takes years.** At each rule's own back-test rate, the fastest needs about half a year of trades to show two standard errors, and most need between one and seven years.
7. **Rules that were taken off belong in the count.** The 29 rule-and-market records removed during the window lost money as a group. A scoreboard of only the rules still running leaves that out.
8. **The replay engine and the simulated account agree trade for trade** when the platform stays up: outside one rule family, 178 of 212 trades matched. So where a rule lost forward, the rule lost; it was not the implementation.

The honest summary is that after three months nothing is proven and nothing that passed has been contradicted, with one exception: a channel-fade rule that was taken off after 11 trades worse than any 11-trade stretch of its back-test. The useful result is knowing how long it will take.

## Where the rest is

Every idea and its level is in `RANKING.md` (in the viewer, the "Ranking" page).
