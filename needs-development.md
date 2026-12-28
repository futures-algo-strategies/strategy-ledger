# Needs development: 11 promising ideas that are not proven

These 11 ideas are neither proven nor dead. Each one looked good after costs, then fell short on evidence instead of losing. Each card shows how it did and says what would settle it.

How an idea leaves this list: it gets one test, with the rules and the pass mark written down first. If it passes, it moves to a forward test. If it fails, it is closed. Settings are not adjusted until something works. Most of these will probably fail, and none of them is advice.

## Past prices can settle these

| Idea | Market | What looks good | What is missing | What would settle it |
|---|---|---|---|---|
| Laguerre RSI multi-timeframe cross, long, with the profit target removed (L0008) | ES | +$39 a trade in 2018-22 and +$32 in 2023-26, per contract after costs. With the original target it made about zero in the later years. | t 1.5 on the later years, against a bar of 2. Ten days made 59 % of the profit, 78 % of trades lose, and NQ made only $4 a trade. | A tick-by-tick replay with the same rules, then a check that the profit does not come from the same days as an ordinary breakout rule. |
| Pre-open range break that fails | NQ | Positive in all 8 years tested. | The two most recent years are too thin to prove anything. Three trades in four lose. | A check of how many of its good days an ordinary breakout rule would also catch. |
| Earlier flow reading on news days | NQ, ES | Positive on both NQ and ES, with t near 3. | It was found by looking back, not predicted. A related test found that deciding earlier was worse. | One test on a later 18 months that played no part in finding it. |
| Resting at the bid or ask for a few seconds | NQ, ES | Saved 0.6 to 1.5 ticks a fill. It would help every thin idea in this ledger. | That comes from a pricing model, not from real fills. | A replay of one complete rule using this order type, including the orders that never fill. |

## Only new trading days can settle these

| Idea | Market | What looks good | What is missing | What would settle it |
|---|---|---|---|---|
| Several lower closes in a row, daily swing long | NQ, QQQ | 82 % wins on 40 futures trades since 2023, and positive on the index fund since 1999. | It beat only 76 % of random holds of the same length in 2023-24, so much of it may be the rising market. | A forward test on simulated trades. |
| Morning flow fade with a skip rule | NQ | Nearly all the profit sat on the days the skip rule keeps. | The skip rule was found by looking back. | A forward record of the kept days and the skipped days, side by side. |
| Volatility-band break with an extreme oscillator | NQ | Positive in 6 of 8 years, before and after 2025. | It fails on ES and partly repeats other trend rules. | A forward test on simulated trades. |
| Hourly channel fade, long only | NQ | Positive in 7 of 8 years, and in an older period it was not built on. | The worst drop was very large for one contract, and a rising market helped it. | A forward test on simulated trades. |
| Trend rule on a leveraged index fund | TQQQ | Beat holding the fund at the same risk, over all years and since 2010. | Weaker on the S&P 500 and nothing on small caps. Whoever wrote the rule had already seen these years. | A paper log with the settings left alone. |
| Expiration-day short | QQQ | t 2.7 on 168 trades, and two other index funds agree. | It is the one lead from 73 rules tested, and it trades about 7 times a year. | A paper log, which will take years. |

## A full history of option prices can settle this

| Idea | Market | What looks good | What is missing | What would settle it |
|---|---|---|---|---|
| Selling short-dated index puts after an up morning | SPY options | Positive in both periods tested. | It is the best of several versions, and part of the first day has no option prices. | One test on complete option quotes. |
