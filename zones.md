# Price zones: what they are and how they are built

When an entry says a trade happens at a price zone, it means a higher-timeframe zone: a band of price taken from hourly or daily candles. The trades themselves are then taken on much shorter bars, mostly 1 to 5 minutes, when price reaches the band. A zone has no direction. The same band can be tested for buying, for selling, or as a target.

The idea behind it is common: if price has turned at the same level several times, it may react there again. These tests asked whether that is true often enough to trade.

![How a higher-timeframe zone is built from hourly wick tips](charts/zones.svg)

## How an hourly zone is built

1. Take the past 365 days of hourly candles, including the overnight session. Prices from older futures contracts are shifted to remove the gap at each contract change, so a level from last spring lines up with today's chart.
2. Mark every wick tip: the high of a candle that has an upper wick, and the low of a candle that has a lower wick. A longer wick counts for more. Its weight is its length as a percentage of price.
3. Group the tips. Going through them in time order, a tip joins the nearest group if it is within 0.03 % of that price, which is about 7.5 points with NQ at 25,000. Otherwise it starts a new group. The centre of a group is the weighted average of its tips.
4. Keep the groups with at least 3 tips that lie within 5 % of the current price. Take the heaviest first, up to 40, and skip any that is closer than 0.15 % to one already taken.
5. Set the width. Each side of the centre gets half the distance between the lowest and the highest tip in the group, but at least 4 ticks and at most 0.035 % of price. With NQ at 25,000 the widest hourly zone is 17.5 points from bottom to top.
6. Do this once a day, at the start of the session at 18:00 New York time, using only candles that have closed by then. The zones stay fixed until the next session, so no test sees a zone before it existed.

## Hourly and daily zones

Daily zones use the same steps with wider settings. There are fewer of them and they are much wider.

| | Hourly zones | Daily zones |
|---|---|---|
| Built from | wick tips of hourly candles | high and low of each daily session |
| Weight of a tip | wick length | all equal |
| Joins a group within | 0.03 % of price | 0.15 % of price |
| Tips needed | 3 | 2 |
| Most zones kept | 40 | 9 |
| Smallest gap between zones | 0.15 % of price | 1 % of price |
| Distance from price | up to 5 % | up to 8 % |
| Width each side | 4 ticks to 0.035 % | 0.10 % to 0.25 % |

## How they were tested

Any set of lines on a chart will show some neat reversals. So most of these tests ran the same trades twice: once on the real zones, and once on the same zones moved to wrong prices, usually by half the typical gap between zones. If the real zones matter, they have to beat the moved ones.

Overall they did not. One idea clearly beat the moved zones in its first simulation, but in a full replay its lead was no bigger than chance: see [L0073](ledger/levels.md). The largest study looked at about 350,000 touches. On NQ 15-minute bars, after breaking out of a zone, price reached the next zone before coming back 64.2 % of the time with real zones and 64.0 % and 63.6 % with two kinds of fake ones.


## A flaw in the earlier tests

Most of the earlier calculated zones used prices that were not adjusted for contract changes. Tips from an older contract then sit about 1 % away and never join a group, so a zone said to cover a year really covered about three months.

The method above is the corrected one. In October 2026, 13 zone entries (breakouts, pullbacks, wick tests and retests) were run on corrected zones, and none passed: see [L0096](ledger/levels.md). The other ideas were not each repeated on the corrected zones.


## Zones marked by hand

Two of the entries used only zones that another trader had marked by hand, and a few others used them for part of the test. The method above started as an attempt to copy zones like those, but it does not reproduce them: the two sets agree little more often than chance. In one test the hand-marked zones did slightly better than moved copies, but not by enough to cover costs.


## When zone means something else

Some entries about fading a move use the words fade zone or stretch zone. That is a distance from a moving average, for example 1 to 2 ATR from the 21-bar volume-weighted average. It moves with price and has nothing to do with the bands described here. Each of those entries says so.


## The 15 entries that use these zones

- L0025 Wick into a zone while two volume-weighted averages are stretched apart: did not hold out of sample
- L0060 Bearish key bar crossing down into a zone, short: data or code error
- L0064 Key bar touching a higher-timeframe price zone: no edge
- L0065 Rejection and Heikin-Ashi reversal entries at another trader's zones: depends on a few outlier days
- L0066 Short on a close down through a zone: no edge
- L0067 Strong-trend pullback into a higher-timeframe price zone: no edge
- L0069 Wick or key-bar rejection out of a zone: no edge
- L0071 Do wick-tip zones attract or reject price (event study): no edge
- L0072 Indicator zone plus a fresh flow bull cross: depends on a few outlier days
- L0073 Laguerre RSI curl dip into a wick-cluster zone: depends on a few outlier days
- L0079 Replay of the 2024 versions of a zone bot: no edge
- L0080 The 2024 zone bot on generated and authored zones, all symbols: one market regime only
- L0096 Zone entries on correctly back-adjusted wick-cluster zones: no edge
- L0107 Multi-timeframe Laguerre momentum scalps: no edge
- L0242 Price zone as a take-profit: no edge

## The 8 entries where zone means a distance from an average

- L0043 Fades inside versus past 1.5 ATR: no edge
- L0046 Mechanical band fades and joins: costs eat the edge
- L0050 Plain fade on tick bars and other zone timeframes: no edge
- L0137 Wick joins at 1.5 to 2 ATR and calm fades: no edge
- L0141 Fade when the forming candle is against the fade: data or code error
- L0195 Joins (and fades) beyond 2 and 3 ATR on a pace signal: no edge
- L0208 Zone-fade exit decomposition and failed-aggression fades: no edge
- L0318 1-2 ATR fade zone on other futures: costs eat the edge
