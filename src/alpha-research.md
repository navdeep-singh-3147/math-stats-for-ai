eb: Trading firms · 9 of 12
title: Signals, backtests and portfolios
lead: The research case decides many researcher offers. You are given an idea or a dataset, and asked whether it makes money. This page covers how to test a signal, the many ways a backtest lies, and how to turn a prediction into positions after costs.
meta: Runnable: leak.py, breadth.py, costs.py
---
## The question behind this page

"Here is a signal. In the backtest it has a Sharpe ratio of 3. Would you trade it?" The right first reaction is suspicion. Interviewers are reported to judge how you check a result about as closely as the model itself [[1]].

If you come from machine learning, you know validation. What changes here: the signal is tiny, the data moves in time, and other people are trying to take the same profit.

## Words you need

| Word | Meaning |
|---|---|
| **Signal, or alpha** | A number for each stock and day that should predict its later return |
| **Information coefficient (IC)** | The correlation between the signal and the return that followed. 0.03 is useful, and 0.10 is suspicious |
| **Sharpe ratio** | Average return divided by its standard deviation, per year. Daily value times $\sqrt{252}$, about 16 |
| **Turnover** | How much of the portfolio you replace each day. It decides your costs |
| **Basis point** | One hundredth of a percent |
| **Drawdown** | The fall from the highest point so far |

## Why a tiny edge can be enough

A coin that wins 51% of the time is worthless once and a fortune a million times. The rule of thumb is the **fundamental law**:

$$\text{IR} \approx \text{IC} \times \sqrt{\text{number of independent bets}}$$

Here IR is the yearly Sharpe ratio before costs.

```text IC of 0.02
One stock, one bet a month           0.02 x sqrt(12)          = 0.07      hopeless
500 stocks, one bet a month          0.02 x sqrt(6,000)       = 1.5       a business
500 stocks that move in 30 groups    0.02 x sqrt(360)         = 0.4       the honest version
```

The last line is where candidates stop too early. Bets on 500 banks and oil companies are not 500 independent bets.

```python breadth.py
import numpy as np
rng = np.random.default_rng(227); days, stocks, ic = 252 * 40, 200, 0.02
def sharpe(common):
    market = rng.normal(size=(days, 1)); r = common**.5 * market + (1 - common)**.5 * rng.normal(size=(days, stocks))
    noise = common**.5 * rng.normal(size=(days, 1)) + (1 - common)**.5 * rng.normal(size=(days, stocks))
    signal = ic * r + (1 - ic**2)**.5 * noise                               # correlation with the return = ic
    pnl = (signal * r).mean(1); neutral = ((signal - signal.mean(1, keepdims=True)) * r).mean(1)
    return [x.mean() / x.std() * 252**.5 for x in (pnl, neutral)]
print(f"rule of thumb, 200 independent bets a day: {ic * (200 * 252)**.5:.1f}")
for c in (0.0, 0.3):
    a, b = sharpe(c); print(f"returns and signals share {c:.0%} of their variance: Sharpe {a:.1f}, after removing the market bet {b:.1f}")
```

If all your signals rise and fall together, and so do the stocks, your 200 small bets become one big bet on the market. The quality collapses. Subtracting the average signal each day removes that bet and brings the quality back. That is why most stock portfolios are **market neutral**.

## Eight ways a backtest lies

:::flow Check a signal in this order. Most ideas should die on the way. Click a box.
n a b 15 90 135 62 | 1. Reason | why should it work? | Who is on the other side, and why do they accept to lose? Without a reason, demand much stronger evidence.
n b r 180 90 135 62 | 2. Timing | known at the time? | Shift the signal by one step. If the profit disappears, you were using the future.
n c a 345 90 135 62 | 3. Universe | dead stocks too? | Use the list of stocks as it was on each day, with the ones that later failed.
n d a 510 90 135 62 | 4. Luck | how many tries? | Count all variants that you or your colleagues tested.
n e t 675 15 130 62 | 5. Costs | after trading? | Spread, fees, and your own effect on the price.
n f t 675 165 130 62 | 6. New data | untouched period | Look at it once.
e a b
e b c
e c d
e d e
e d f
:::

1. **Look-ahead.** The signal uses something that was not known yet: a closing price to trade at that same close, or an earnings figure on the quarter's last day, although it was published five weeks later.
2. **Survivorship.** You test on companies that exist today. The ones that failed are missing.
3. **Revised data.** Economic figures are corrected months later. Use the first version.
4. **Many tries.** The best of 100 useless signals looks excellent.
5. **Overlapping returns.** Five-day returns that are measured every day share four days. Your t-statistic is far too large.
6. **One lucky period.** All the profit comes from March 2020.
7. **Costs left out.** Fast signals suffer most.
8. **A hidden simple bet.** Your "new" signal is mostly momentum, size, or the market. Regress it on known factors, and look at what is left.

```python leak.py
import numpy as np
rng = np.random.default_rng(229); T, N = 252 * 5, 300
r = rng.normal(0, 0.02, (T, N))                                             # pure noise: nothing can work
sharpe = lambda x: x.mean() / x.std() * 252**.5
def test(signal, ret): z = signal - signal.mean(1, keepdims=True); return sharpe((z * ret).mean(1))
avg3 = (r[2:] + r[1:-1] + r[:-2]) / 3                                       # three-day average that ends today
print(f"trade tomorrow's return with today's average : Sharpe {test(avg3[:-1], r[3:]):6.1f}")
print(f"off by one row: trade TODAY's return with it : Sharpe {test(avg3, r[2:]):6.1f}")

tries = [test(rng.normal(size=(T, N)), r) for _ in range(300)]
print(f"best of 300 random signals over 5 years      : Sharpe {max(tries):6.1f}")

alive = r.sum(0) > np.quantile(r.sum(0), 0.2)                               # drop the worst 20% of companies
print(f"buy everything that 'still exists today'     : Sharpe {sharpe(r[:, alive].mean(1)):6.1f}")
```

There is nothing to find in this data. Three common mistakes still "found" something.

## How sure is a Sharpe ratio?

$$\text{standard error} \approx \frac{1}{\sqrt{\text{years}}}$$

```text A Sharpe of 1.0, measured over 4 years
Standard error   1/sqrt(4) = 0.5        95% range: 0 to 2
To be sure that 1.0 is above zero (t = 2) you need 4 years. For 0.5, you need 16 years.
The best of 50 useless ideas over 4 years:  about 2.25 standard errors = Sharpe 1.1
So "1.1, the best of the 50 that I tried" is exactly what luck looks like.
```

**What to do about it.** Keep a list of everything you tried. Prefer ideas with a reason. Raise the bar with the number of tries. Keep one period that nobody touches. And check that nearby settings work too: a signal that works with 20 days but not with 18 or 22 is noise.

### Cross-validation for time series

Random folds leak, because neighbouring days share information. Train on the past, and test on the next period. If your target covers five days, leave a gap of at least five days between training and test. This is called **purging**.

```text Walk forward, with a gap
Train 2015-2018 | gap | test 2019
Train 2015-2019 | gap | test 2020
Train 2015-2020 | gap | test 2021
```

## From a prediction to a position

**Size by edge and risk.** For independent assets, the best position is proportional to expected return divided by variance. In general it is $w \propto \Sigma^{-1}\mu$: take more of what pays, less of what is risky, and offset what moves together.

```text Two ideas
A: expected 2%, sd 10%       2 / 100 = 0.020
B: expected 2%, sd 20%       2 / 400 = 0.005
Hold four times as much of A as of B, although the expected return is the same.
```

In practice $\mu$ is so noisy that this formula produces wild positions. People shrink the predictions, simplify the covariance matrix (see [Linear algebra](#linear-algebra)), and put limits on each position.

**Combining signals.** Two signals with IC 0.03 each, which are unrelated, give $0.03 \times \sqrt2 = 0.042$ together. If their correlation is 0.8, you get only 0.032. So a weak but *different* signal is worth more than another copy of a good one.

## Costs decide which signals live

```python costs.py
import numpy as np
print("A signal earns this many basis points per unit held, and fades over time. Each trade costs 10 bp.")
print("half-life   gross a day   replaced a day   cost a day   net a day")
for hl, gross in ((0.5, 6.0), (2, 3.0), (10, 1.5), (40, 0.6)):
    turnover = 1 - 0.5 ** (1 / hl); cost = 10 * turnover
    print(f"{hl:6} days {gross:10.1f} {turnover:15.0%} {cost:12.2f} {gross - cost:11.2f}")
```

The signal with the highest gross profit loses money, because it replaces most of the portfolio every day. A slow and boring one wins. The best answer for the first signal is often to trade it *partially*: move only some of the way to the new target, or use it to time trades that you wanted to make anyway.

**Your own trades move the price.** A common rule is that this **impact** grows with the square root of size: $\text{impact} \approx \sigma\sqrt{\frac{\text{your volume}}{\text{daily volume}}}$. With a daily volatility of 2%, trading 1% of the day's volume costs about 0.2%. So each strategy has a **capacity**: the amount of money at which costs eat the profit.

## The order book in five minutes

The **order book** lists what people are willing to buy and sell.

```text A small order book
        Bids (buyers)              Asks (sellers)
        99.98   x 300              100.00  x 200
        99.97   x 500              100.01  x 900
        99.96   x 800              100.02  x 400
Spread 0.02.    Middle 99.99.
Buy 500 now:    200 at 100.00 and 300 at 100.01    average 100.006.    You paid 0.016 above the middle.
```

- **A market order** trades now, and pays the spread.
- **A limit order** waits, and may earn the spread. But it is filled most often when the price is about to move against you. That is adverse selection again.
- **Imbalance.** More buyers than sellers near the top suggests that the next move is up. Weight the middle by it: $\frac{300 \times 100.00 + 200 \times 99.98}{500} = 99.992$, a little above the simple middle.
- **Position in the queue** matters, because orders at the same price are filled in order of arrival.

## A research case, answered

:::dlg
**Interviewer:** You have daily prices for 3,000 stocks over ten years, and a dataset that counts how often each company is mentioned in the news. Is there a signal?

**Candidate:** First a reason. More attention may push prices up for a few days as people buy, and then they fall back. So I expect a rise and then a reversal, stronger in small companies.

Then the data. When was each mention available? I need the publication time, not the date in the article. Did the source cover the same companies in all ten years, or were they added after they became famous? I'd plot the number of companies covered per month.

The signal: mentions today compared with that company's own usual level, because big companies are always mentioned. Then I rank stocks each day, so that outliers don't matter, and make it neutral to sector and size.

**Interviewer:** You find an IC of 0.015 for the next day.

**Candidate:** With 2,500 days, the standard error of the average daily IC matters. If daily ICs vary by 0.05, it's 0.05/50 = 0.001, so t is 15. That's very high for this kind of idea, so I would suspect a leak first. I'd delay the signal by one more day. If it falls to zero, either it is very fast or the timestamps are wrong.

**Interviewer:** It falls to 0.005.

**Candidate:** So part of it is fast, or leaks. I'd check the articles by hour: do they come *after* the price move? News often reports moves that have already happened. I'd test only articles published before the open, and trade at the open.

Then costs. At one day of holding, turnover is large. An IC of 0.005 with a daily spread between stocks of 2% is 1 basis point per unit of signal. The cost is several. So it isn't tradable alone. I might use it to decide *when* to do trades from slower signals.

**Interviewer:** So was it a waste of time?

**Candidate:** No. I'd write down what I tried, so that it counts in the number of tests. And I'd check the reversal over the following weeks, which was my original idea and would have much lower turnover. But I'd say in advance that this is my second test on the same data.
:::

:::say Say it in the interview: "your signal has a Sharpe of 3. What next?"
"I'd try to kill it. First timing: I delay it by one step and see whether it survives. Then the universe: does it include companies that no longer exist? Then I ask how many versions were tried before this one. Then I subtract realistic costs, look at the profit per year and per sector, and regress it on known factors. If it's still alive, I look once at a period that nobody has touched. I expect maybe half of the backtest's Sharpe in real trading, so I'd size it for that."
:::

## Traps

- **Reporting $R^2$ and stopping.** An $R^2$ of 0.1% can be a fortune, and 5% is almost certainly a mistake.
- **Tuning on the final period**, even once. Then it is training data.
- **Predicting prices and not returns.** Prices are close to a random walk, so any model looks brilliant: tomorrow is close to today.
- **Machine learning first.** Begin with a ranked signal and a straight line. Add complexity only if it wins on later data.

## Practice

:::qa [Alpha research|1] A strategy earns 0.04% a day on average, with a daily standard deviation of 0.8%. What is the Sharpe ratio, and how long until you are fairly sure that it is real?
$0.05$ a day, times 15.9, is 0.79 a year. For a t-value of 2 you need $(2/0.79)^2 = 6.4$ years.
:::

:::qa [Alpha research|1] Why does a model that predicts tomorrow's *price* reach $R^2 = 0.99$?
Because tomorrow's price is almost today's price. Predicting "no change" reaches the same. Look at the $R^2$ for *returns*, and compare with the no-change forecast.
:::

:::qa [Alpha research|2] You measure five-day returns every day and get a t-statistic of 4. What is wrong?
Neighbouring returns share four of five days, so you have about one fifth as many independent observations. The t-value is too large by about $\sqrt5 = 2.2$, so the honest one is near 1.8. Use every fifth day, or Newey-West errors with at least four lags.
:::

:::qa [Alpha research|2] Signal A has an IC of 0.03. Signal B has 0.02, and its correlation with A is 0.8. Should you add B?
Hardly. The best combination has $IC^2 = \frac{0.03^2 + 0.02^2 - 2(0.8)(0.03)(0.02)}{1 - 0.64} = 0.00094$, so 0.031. What matters is the part of B that A does not contain: $0.02 - 0.8 \times 0.03 = -0.004$, slightly negative. B only helps as a small hedge.
:::

:::qa [Alpha research|2] You doubled the money in a strategy, and profits rose by only 20%. Explain.
Impact. Trading costs per unit grow with the square root of size, so total cost grows with the power 1.5, while the gross profit only doubles. Near capacity, more money adds little. Trade more slowly, spread the trades over the day, or stop growing.
:::

:::qa [Alpha research|3] A 25-factor model and a 100-factor model. The second one performs 25% better in the backtest. Which one do you use?
First ask: in which data? In the training period, more factors always win. On later data, I would test the difference itself: daily profit of one minus the other, with a standard error. A gain from a Sharpe of 1.0 to 1.25 cannot be seen in a few years. Then stability: do the 75 extra factors keep their signs from year to year? And costs, because more factors usually trade more. Without strong evidence I would keep 25, or shrink the 100 heavily. A question like this is reported from AQR [[1]].
:::

:::qa [Alpha research|3] Two strategies each have a Sharpe of 1, and their correlation is $\rho$. What is the Sharpe of an equal mix? When does adding a strategy with Sharpe 0.5 help?
Return 2, sd $\sqrt{2 + 2\rho}$: Sharpe $\frac{2}{\sqrt{2+2\rho}}$. Unrelated: 1.41. With $\rho = 0.5$: 1.15. A new strategy helps if its Sharpe is above $\rho$ times the existing one. So one with 0.5 helps if its correlation with the first is below 0.5.
:::

:::qa [Alpha research|3] How would you test whether a trader is skilled or lucky?
Compare with a sensible base: subtract the return that you would get from the same market and factor exposure. Then the t-value is the Sharpe of the rest times $\sqrt{\text{years}}$. Correct for selection: you are asking because the results were good, and the best of 100 traders without skill looks excellent. Better evidence comes from many small bets: does the price move in their favour after each trade, more often than after random trades at the same times?
:::

:::keys Key takeaways
- Try to kill the signal: timing, universe, number of tries, costs, new data.
- Quality is IC times the root of *independent* bets.
- A Sharpe ratio has an error of about one over the root of the years.
- A weak, different signal beats another copy of a good one.
:::

## References

1. Aced. [Quant researcher interview guide](https://www.aced.io/blog/quant-researcher-interview-guide). Says that checking for overfitting, leakage and false discoveries carries the most weight in research cases, with reported questions from ten firms.
