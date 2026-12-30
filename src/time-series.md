eb: Statistics · 11 of 11
title: Time series and survival
lead: Two topics where the usual "independent rows" rule fails. Time series values depend on yesterday, and survival data contains people whose story has not finished yet. Both appear in forecasting, churn and quant interviews.
meta: Runnable: spurious.py, km.py
---
## The question behind this page

Your weekly active users and the price of gold have a correlation of 0.8 over three years. Does it mean anything? Almost surely not. Two unrelated series that each wander will often look strongly related, and the standard p-value will agree with the illusion.

## Autocorrelation and stationarity

- **Autocorrelation**: the correlation of a series with its own past. At lag 7, it compares each day with the same day last week.
- **Stationary**: the mean, variance and autocorrelations do not change with time. Most methods need this, and most business series are not stationary.
- **Differencing**: use the change from one period to the next. It turns a random walk into plain noise.

```python spurious.py
import numpy as np
from scipy import stats
rng = np.random.default_rng(13)
reps, T = 2000, 156                                         # 3 years of weekly data

def false_alarm(make, diff=False):
    hits, big = 0, 0
    for _ in range(reps):
        a, b = make(), make()
        if diff: a, b = np.diff(a), np.diff(b)
        r, p = stats.pearsonr(a, b); hits += p < .05; big += abs(r) > .5
    return f"p < 0.05 in {hits/reps:4.0%}   |r| > 0.5 in {big/reps:4.0%}"

walk = lambda: np.cumsum(rng.normal(size=T))
print("independent noise           ", false_alarm(lambda: rng.normal(size=T)))
print("independent random walks    ", false_alarm(walk))
print("the same walks, differenced ", false_alarm(walk, diff=True))
```

Pairs of completely unrelated random walks "correlate significantly" most of the time. Differencing fixes it. This is called **spurious regression**. The exception is **cointegration**: two series that each wander but never drift far apart, such as spot and futures prices. Then the gap between them is stationary, and regression on levels is meaningful.

## Models, by what they assume

| Model | Idea | Use |
|---|---|---|
| Naive, seasonal naive | Tomorrow is like today, or like the same day last week | The baseline every forecast must beat |
| Exponential smoothing | Weighted average, recent counts more; can add trend and season | Many short business series |
| AR($p$) | Regress on the last $p$ values | Momentum, mean reversion |
| MA($q$) | Depends on the last $q$ shocks | Short-lived disturbances |
| ARIMA | Difference, then AR and MA | The classic general model |
| GARCH | The *variance* depends on recent variance | Volatility in returns |
| Gradient boosting on lags | Learns from lags, calendar, promotions | Many related series with covariates |

```text Example: AR(1) in plain numbers
x(t) = 0.8 x(t-1) + noise with standard deviation 3
Long-run standard deviation = 3 / sqrt(1 - 0.8²) = 5
A shock of +10 is worth 8, then 6.4, then 5.1 ... Half-life = ln(0.5)/ln(0.8) = 3.1 periods
With coefficient 1 it never fades: that is a random walk.
```

### Evaluating a forecast

Never shuffle time. Train on the past and test on the future, moving the split point forward several times (rolling-origin evaluation). Beware of features that would not have been known at the time. Report an error your users understand, and compare it with the seasonal naive forecast. MAPE explodes near zero and favours forecasts that are too low, so consider WAPE (total absolute error over total volume).

:::warn Error bars on autocorrelated data
With lag-one autocorrelation $\rho$, the effective number of independent points is about $n\frac{1-\rho}{1+\rho}$. For $\rho = 0.8$, 365 days are worth about 41. Use Newey-West standard errors or a block bootstrap, which resamples whole stretches of time.
:::

## Survival analysis: when the story is not finished

You want the average customer lifetime. Many customers are still active. You know they lasted *at least* this long, but not how long they will last. This is **censoring**.

```text Example: the two wrong ways
Five customers. Months observed: 3 (left), 5 (left), 8 (still here), 10 (left), 12 (still here)
Drop those still here:        (3 + 5 + 10) / 3 = 6.0      ignores the loyal ones
Treat them as having left:    (3+5+8+10+12) / 5 = 7.6     still too short
With a constant churn rate:   total months / number who left = 38 / 3 = 12.7
```

The **survival function** $S(t)$ is the chance of lasting beyond $t$. The **hazard** $h(t)$ is the chance of leaving now, given survival until now. The **Kaplan-Meier** estimate multiplies the survival chance at each time someone leaves:

$$\hat S(t) = \prod_{t_i \le t}\left(1 - \frac{d_i}{n_i}\right)$$

Here $d_i$ people leave at time $t_i$, out of $n_i$ still being observed just before.

```python km.py
import numpy as np
T    = np.array([3, 5, 8, 10, 12])
left = np.array([1, 1, 0, 1, 0])          # 1 = churned, 0 = still a customer (censored)

S = 1.0
print("month  at risk  left  survival")
for t in np.unique(T[left == 1]):
    n, d = np.sum(T >= t), np.sum((T == t) & (left == 1))
    S *= 1 - d / n
    print(f"{t:5} {n:8} {d:5} {S:9.2f}")
```

Censored customers count in "at risk" up to the moment we last saw them, then drop out silently. That uses what they tell us, and no more.

- **Log-rank test** compares two survival curves.
- **Cox proportional hazards** relates the hazard to covariates: $h(t \mid x) = h_0(t)e^{\beta x}$. A hazard ratio $e^\beta = 0.7$ means 30% lower risk of leaving at any moment. It assumes this ratio is constant over time, so check it.
- Both assume **censoring is uninformative**: those we stop observing are not about to leave in unusual numbers.

:::say Say it in the interview: "how would you estimate customer lifetime?"
"Averaging the lifetimes of customers who left is biased low, because the longest-lived are still active. This is censored data, so I'd use a Kaplan-Meier curve to see retention by month, including current customers for as long as we have observed them. Then I'd compare segments, and use a Cox model if I need drivers. For lifetime value I'd multiply the monthly survival by margin and discount it, and I'd be explicit about how I extrapolate beyond the oldest cohort, because that's where most of the uncertainty is."
:::

## Worked by hand

### Split a series into trend, season and leftovers

Two weeks of daily orders, with one obvious weekend bump.

| | Mon | Tue | Wed | Thu | Fri | Sat | Sun | Week average |
|---|---|---|---|---|---|---|---|---|
| **Week 1** | 90 | 95 | 95 | 100 | 110 | 140 | 140 | 110 |
| **Week 2** | 100 | 104 | 106 | 110 | 120 | 151 | 149 | 120 |

:::walk
1. **Trend**: the weekly average rose from 110 to 120. Averaging over a full week removes the weekday pattern.
2. **Season**: divide each day by its week's average. Saturday: 140/110 = 1.27 and 151/120 = 1.26, so Saturdays run about 27% above average. Monday: 0.82 and 0.83.
3. **Leftover**: whatever trend × season does not explain. This is where you look for real events.
4. **Forecast next Saturday**: the next weekly average is about 130, times 1.265 = 164.
:::

If next Saturday brings 140, it equals an earlier Saturday and still is a bad day: 15% under what trend and season predict.

### Exponential smoothing in one line

New level = part of today's value + the rest of the old level. With a weight of 0.3:

```text Example: following a level
Start at 100.   Actual values: 110, 120, 90
After 110:   0.3 x 110 + 0.7 x 100   = 103.0
After 120:   0.3 x 120 + 0.7 x 103   = 108.1
After  90:   0.3 x  90 + 0.7 x 108.1 = 102.7      this is the forecast for tomorrow
```

A large weight reacts fast and is jumpy. A small one is calm and late. Choose the weight that would have forecast the past best.

### Is my forecast any good?

Always compare with the simplest rule: "same as this day last week".

| Day | Actual | Your model | Error | Last week's value | Error |
|---|---|---|---|---|---|
| 1 | 100 | 98 | 2 | 90 | 10 |
| 2 | 110 | 115 | 5 | 104 | 6 |
| 3 | 150 | 141 | 9 | 142 | 8 |

Your average error is 5.3, and the simple rule's is 8. The model earns its place. If it had been the other way round, use the simple rule and drop the model.

### Kaplan-Meier with a story

Ten customers join together. You watch for six months.

```text Follow the survivors
Month 2:  1 leaves out of 10.            Survival = 9/10                = 0.90
Month 3:  2 move abroad (not churn).     No change. Only 7 are now being watched.
Month 4:  1 leaves out of 7.             Survival = 0.90 x 6/7          = 0.77
Month 6:  2 leave out of 6.              Survival = 0.77 x 4/6          = 0.51
```

The two who moved abroad counted fully until month 3, and then left the calculation. Calling them churned would give a survival of 0.40, and ignoring them from the start would waste three months of good behaviour.

## Going deeper

### Where the AR(1) numbers come from

For $x_t = \phi x_{t-1} + \varepsilon_t$ with $|\phi| < 1$: taking variances, $V = \phi^2V + \sigma^2$, so $V = \sigma^2/(1-\phi^2)$. The correlation at lag $k$ is $\phi^k$. The forecast $k$ steps ahead is $\phi^k x_t$, and its error variance grows as $\sigma^2(1 + \phi^2 + \dots + \phi^{2(k-1)})$ up to $V$. So for a stationary series, uncertainty **levels off**. For a random walk ($\phi = 1$), it grows without limit, like $\sqrt k$. Look at how a vendor's forecast band widens, and you can tell which one it assumes.

### Reading autocorrelation plots

| Pattern | Suggests |
|---|---|
| ACF fades slowly, almost straight | Not stationary: difference it |
| ACF fades quickly, PACF stops at lag $p$ | AR($p$) |
| ACF stops at lag $q$, PACF fades | MA($q$) |
| Spikes at 7, 14, 21 | Weekly season |
| After fitting: nothing outside the bands | The model has captured the structure |
| ACF of *squared* residuals not flat | Changing volatility: GARCH |

### Does X help predict Y? Granger causality

Regress $Y$ on its own past, then add the past of $X$. If the error falls significantly, $X$ **Granger-causes** $Y$. The name oversells it: it means "helps to predict", not "causes". Umbrella sales may Granger-cause rain. A third series that leads both will also produce it.

### Measuring an event's effect: interrupted time series

Fit a model on the period before, with predictors the event could not touch, and project it forward. The effect is actual minus projected.

```python its.py
import numpy as np, statsmodels.api as sm
rng = np.random.default_rng(103)
T, t0 = 180, 120; t = np.arange(T)
other = 100 + 0.1 * t + 10 * np.sin(2 * np.pi * t / 7) + np.convolve(rng.normal(0, 3, T + 6), np.ones(7) / 7, "valid") * 3
y = 20 + 0.8 * other + rng.normal(0, 3, T); y[t0:] += 6                    # the event adds 6 a day
naive = y[t0:].mean() - y[:t0].mean()
fit = sm.OLS(y[:t0], sm.add_constant(other[:t0])).fit()
gap = y[t0:] - fit.predict(sm.add_constant(other[t0:]))
print(f"after minus before           {naive:5.1f}    (includes the trend)")
print(f"after minus projection       {gap.mean():5.1f}    truth 6.0")
fake = y[60:t0] - sm.OLS(y[:60], sm.add_constant(other[:60])).fit().predict(sm.add_constant(other[60:t0]))
print(f"placebo date, day 60         {fake.mean():5.1f}    should be near 0")
```

### Survival: hazards, and how the curves connect

Everything follows from the hazard: $S(t) = \exp\left(-\int_0^t h(u)\,du\right)$. A constant hazard gives the exponential, a rising one means ageing, and a falling one means that survivors are increasingly loyal.

**A trap: a falling hazard can be an illusion.** Mix customers with constant 5% and constant 30% monthly churn. The second group leaves early, so the *overall* hazard falls although nobody's own risk changed.

```text Example: 1,000 customers, half at 5% and half at 30% monthly churn
Month        Low-risk left   High-risk left    Overall churn that month
  1              500              500                17.5%
  3              451              245                13.8%
  6              387               84                 9.5%
 12              284               10                 5.8%
"Customers become loyal with time" is not supported. The mix changed.
```

This matters when you act. If individuals truly become more loyal, keeping someone for three months has lasting value. If it is only the mix, it does not.

### Competing risks

A subscription can end because the user cancels or because the card fails. Treating card failures as censored assumes those users would have behaved like the rest. It also overstates the chance of cancelling, since the separate curves can add up to more than 100%. Use the **cumulative incidence function** to answer "what share will have cancelled by month 12?".

### Backtest overfitting, with a number

If you try $N$ worthless strategies over $Y$ years, the best Sharpe ratio is about $\sqrt{2\ln N / Y}$ by luck alone. For 200 strategies and 5 years that is $\sqrt{10.6/5} = 1.46$: a "good" strategy made of noise. Reporting $N$ is part of reporting the result.

## Traps

- **Random cross-validation on time series**: it leaks the future.
- **Calling a drop on Sunday an anomaly.** Compare with the same weekday.
- **Immortal time bias**: "users who reached level 10 stay longer". They had to stay to reach it. Start the clock at the milestone for both groups.
- **Overfitting a trading signal.** If you try 200 random signals over ten years, the best will look strong by luck. Report how many you tried.

## Practice

:::qa [Time series|1] Daily orders fell 12% from Sunday to Monday. Is something wrong?
Compare with typical Monday-to-Sunday changes, not with yesterday. Work out the usual ratio from the last 8 weeks and its spread, check holidays, and see whether the drop is outside that range. A seasonal baseline turns a scary number into an ordinary one, or confirms it.
:::

:::qa [Time series|2] How do you test whether a series is a random walk?
Use an augmented Dickey-Fuller test, whose null is a unit root (random walk). Rejecting it suggests stationarity. KPSS has the opposite null, so using both is informative. Low power is a known problem: slow mean reversion looks like a random walk in short data. Also look at the plot and the autocorrelation function.
:::

:::qa [Time series|2] Your churn model says users who contact support churn less. Why might this be an artefact?
Users who stay longer have more time to contact support, which is immortal time bias. Treat contact as a time-varying covariate: compare those who contacted support by day 30 with those who had not, among users still active at day 30, and follow both from then on.
:::

:::qa [Time series|3] A strategy has a mean daily return of 0.05% and a daily standard deviation of 1%. What is its annual Sharpe ratio, and how long until you are confident it is not luck?
Annual Sharpe: $\frac{0.05}{1}\sqrt{252} = 0.79$ (ignoring the risk-free rate). The t-statistic after $Y$ years is about $0.79\sqrt Y$, so reaching 2 needs $(2/0.79)^2 \approx 6.4$ years. If this was the best of many strategies tried, the bar is higher.
:::

:::keys Key takeaways
- Two trending series correlate for no reason. Difference first.
- Validate forward in time, against a seasonal naive baseline.
- Autocorrelation shrinks the effective sample size sharply.
- Unfinished cases are censored: never drop them, never treat them as finished.
:::

## References

1. Hyndman and Athanasopoulos. [Forecasting: Principles and Practice, 3rd edition](https://otexts.com/fpp3/). Free online text covering smoothing, ARIMA and forecast evaluation.
2. lifelines. [Documentation](https://lifelines.readthedocs.io/). Kaplan-Meier, log-rank and Cox models in Python.
