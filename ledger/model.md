# Models

3 rejected ideas. Columns and units are explained in the README.

## L0322 · Gradient-boosted model on chart action

*model · NQ; ES · 1/5/15-min decisions · closed: no edge · 2026-10 · bar or data study*

**Idea.** Train a model on about 150 chart features (bar shape, volume-weighted averages on several timeframes, volume, key levels, time of day) to pick bracket trades.

**Test.** NQ and ES minute bars 2014 to 2026-09, walk-forward by year 2019 to 2026, triple-barrier labels at 1.5 ATR, top-decile trades against 20 random seeds.

**Result.** AUC 0.52 to 0.57 everywhere. NQ 5-minute long +$11 a trade; NQ 15-minute long +$66 a trade (8 of 8 years) but ES -$3 and the random control also made about $20,000. Time of day was 24 % of the model's gain, levels 17 %, 60-minute bar shape 16 %.

**Verdict.** Fails every cell; chart features top out near AUC 0.55 and cannot pay the bracket.

## L0323 · Outcome-trained filter on a bot's fade entries

*model · MNQ; NQ · 1-min · closed: no edge · 2026-11*

**Idea.** Train a classifier on whether the bot's own fade entries won, and take only the predicted winners.

**Test.** Trained on 17,150 entries from 2025 and tested once on 14,945 from 2026.

**Result.** Naive Bayes take -$2.04 against skip -$2.44 a micro (gap +0.40, twice the standard error 0.90); logistic gap +0.35. Stacking with a second, separately trained model added nothing.

**Verdict.** Fail: the takes still lose.

## L0324 · Pre-open forecast of trend-group loss days

*model · NQ; ES · Daily · closed: did not hold out of sample · 2026-11*

**Idea.** Fit a logistic or boosted model before the open to forecast days when the trend rules lose, and trade half size on those days.

**Test.** Judged against a book scaled to the same net and against placebos.

**Result.** 2023-24 looked good (AUC 0.60) but 2025-26 failed against the same-net scaled book and the placebos.

**Verdict.** Fifth machine-learning failure; do not retry day-level profit prediction.
