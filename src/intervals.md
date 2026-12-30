eb: Statistics · 3 of 11
title: Confidence intervals and bootstrap
lead: An estimate without a range is half an answer. This page covers what a confidence interval really claims, how to build one for means, proportions, differences and awkward metrics, and how the bootstrap gives you an interval when no formula exists.
meta: Runnable: intervals.py | 1 simulator
---
## The question behind this page

"How would you explain a confidence interval to a business person?" has been reported as a Meta interview question [[1]]. The formula is easy. Saying it correctly is not, and interviewers listen for one particular mistake.

## What a 95% interval means

Imagine repeating the study many times, computing an interval each time. About 95% of those intervals would contain the true value. The 95% describes **the method**, not the one interval in front of you.

:::sim ciSim | Simulator · 100 studies of the same truth | which intervals miss?
:::

| Statement about "4.6% to 5.4%" | Correct? |
|---|---|
| "The method that produced this range captures the truth 95% of the time" | Yes |
| "Values inside the range are compatible with our data; values outside are not, at the 5% level" | Yes |
| "There is a 95% probability that the true rate is in this range" | No, not in the classical sense. That is a [Bayesian credible interval](#bayesian) and needs a prior |
| "95% of users convert at between 4.6% and 5.4%" | No. That describes people, not the average |
| "If we repeat the test, there is a 95% chance the new estimate lands in this range" | No. It is about 83%, because the new estimate has its own noise |

:::say Say it in the interview: to a business person
"Our best estimate is that conversion is 5%. Because we measured a sample of users and not everyone, the real figure could be a little different. A reasonable range is 4.6% to 5.4%. If we ran this kind of study many times, ranges built this way would contain the true figure about 95 times in 100. So plan for the low end as well as the middle. If 4.6% would still make the project worthwhile, we are in good shape."
:::

The last sentence turns statistics into a decision. That is what a business person needs.

## The general recipe

$$\text{estimate} \pm \text{critical value} \times \text{standard error}$$

| Quantity | Standard error | Critical value |
|---|---|---|
| Mean | $s/\sqrt n$ | $t_{n-1}$, or 1.96 for large $n$ |
| Proportion | $\sqrt{\hat p(1-\hat p)/n}$ | 1.96, but see Wilson below |
| Difference of means | $\sqrt{s_1^2/n_1 + s_2^2/n_2}$ | $t$ or 1.96 |
| Difference of proportions | $\sqrt{\frac{\hat p_1(1-\hat p_1)}{n_1} + \frac{\hat p_2(1-\hat p_2)}{n_2}}$ | 1.96 |
| Paired difference | $s_d/\sqrt n$, using the per-pair differences | $t_{n-1}$ |

```text Example: a mean, by hand
16 delivery times: mean 32 minutes, s = 8.
Standard error  = 8 / sqrt(16) = 2
t with 15 degrees of freedom = 2.13
Interval        = 32 ± 2.13 x 2 = 27.7 to 36.3 minutes
With the normal 1.96 you would get 28.1 to 35.9: too narrow for such a small sample.
```

**Why t and not normal?** We estimated $\sigma$ by $s$, and that estimate is itself uncertain. The t-distribution's heavier tails pay for this. By 30 or more degrees of freedom the difference is small.

### Quick mental versions

- A proportion near 50% from $n$ people has a margin of about $1/\sqrt n$: 1,000 people give about ±3 points.
- **Rule of three:** if you saw 0 events in $n$ trials, the 95% upper limit is about $3/n$. No failures in 300 runs still allows a 1% failure rate.
- Halving the width needs four times the data.

## Proportions: use Wilson near 0 or 1

The textbook formula, called Wald, breaks when counts are small. With 0 conversions out of 20 it gives "0% ± 0%", which claims certainty. The **Wilson interval** solves for all $p$ values that a test would not reject. It never leaves 0 to 1 and behaves well at small counts.

## When two intervals overlap

Overlapping intervals do **not** prove there is no difference. The right check is the interval for the *difference*.

```text Example: overlapping intervals, real difference
A: 5.0% ± 0.30        4.70 to 5.30
B: 5.5% ± 0.31        5.19 to 5.81       they overlap
Difference: 0.5, margin sqrt(0.30² + 0.31²) = 0.43
Interval for the difference: 0.07 to 0.93     excludes zero
```

Margins combine as the root of the sum of squares, which is smaller than their plain sum. If the intervals do *not* overlap, there is a difference. If one's centre lies inside the other's interval, there is no significant one. In between, compute.

## The bootstrap

Some quantities, such as a median, a ratio or an AUC, have no simple standard error. The **bootstrap** imitates "repeat the study" using only your data.

:::flow The bootstrap: your sample stands in for the population.
n a b 15 40 160 66 | Your sample | n users | One row per independent unit. If a user has many rows, the user is the unit, and all their rows move together.
n b b 215 40 160 66 | Resample | n users, with; replacement | Some users appear twice, others not at all. About 63% of distinct users appear in each resample.
n c a 415 40 150 66 | Compute metric | on the resample,; 5,000 times | Exactly the same calculation as on the real data: median, p95, AUC, ratio.
n d t 605 40 140 66 | Interval | 2.5% to 97.5% | After thousands of repeats, take the middle 95% of the values.
e a b
e b c
e c d
:::

```python intervals.py
import numpy as np
from scipy import stats
rng = np.random.default_rng(8)

def wald(k, n):
    p = k / n; e = 1.96 * np.sqrt(p * (1 - p) / n); return p - e, p + e
def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z*z/n
    c = (p + z*z/(2*n)) / d; e = z * np.sqrt(p*(1-p)/n + z*z/(4*n*n)) / d
    return max(0.0, c - e), min(1.0, c + e)

show = lambda t: f"{t[0]:7.2%} to {t[1]:6.2%}"
for k, n in [(0, 20), (2, 40), (500, 10000)]:
    print(f"{k:>3}/{n:<6} Wald {show(wald(k, n))}    Wilson {show(wilson(k, n))}")

# Bootstrap: median and p95 of order values, and a ratio metric (revenue per session)
n = 1500
sessions = rng.poisson(6, n) + 1
revenue = sessions * rng.lognormal(3, 1.0, n)
def boot(metric, reps=4000):
    vals = [metric(rng.integers(0, n, n)) for _ in range(reps)]     # resample USERS
    return np.percentile(vals, [2.5, 97.5])
everyone = np.arange(n)
for name, m in {"median revenue per user": lambda i: np.median(revenue[i]),
                "95th percentile":         lambda i: np.percentile(revenue[i], 95),
                "revenue per session":     lambda i: revenue[i].sum() / sessions[i].sum()}.items():
    lo, hi = boot(m)
    print(f"{name:25} {m(everyone):7.1f}   95% interval {lo:6.1f} to {hi:6.1f}")
```

### When the bootstrap fails

- Extremes such as the maximum, or percentiles with only a handful of points beyond them.
- Very small samples, where your data is a poor stand-in for the population.
- Dependent rows. Resample whole users, stores or time blocks.
- Infinite-variance data.

The **BCa** version corrects for bias and skew and is worth naming. `scipy.stats.bootstrap` uses it by default.

## Three intervals people confuse

| Interval | Answers | Width as $n$ grows |
|---|---|---|
| Confidence | Where is the *average*? | shrinks to zero |
| Prediction | Where will *one new value* fall? | shrinks to about $\pm 1.96\sigma$ and stops |
| Tolerance | What range holds 95% of *individuals*, with stated confidence? | settles similarly |

In the delivery example above, telling a customer "28 to 36 minutes" would be a mistake, because that range is for the average. Their single delivery needs the prediction interval, $32 \pm 2.13 \times 8\sqrt{1 + 1/16}$, or about 14 to 50 minutes.

## Worked by hand

### Interval 1: a proportion

**120 of 400 users clicked.**

```text Solution
Estimate         120/400                      = 0.30
Standard error   sqrt(0.30 x 0.70 / 400)      = 0.0229
Margin           1.96 x 0.0229                = 0.045
Interval         0.30 ± 0.045                 = 25.5% to 34.5%
Say it           "About 30% clicked. The real rate is plausibly between 25% and 35%."
```

### Interval 2: the difference between two averages

**Team A: 50 tickets, mean 32 minutes, sd 10. Team B: 60 tickets, mean 28, sd 12.**

```text Solution
Difference       32 - 28                          = 4 minutes
Standard error   sqrt(10²/50 + 12²/60)
                 = sqrt(2.0 + 2.4)                = 2.10
Margin           1.98 x 2.10                      = 4.2      (t with about 108 degrees of freedom)
Interval         4 ± 4.2                          = -0.2 to 8.2 minutes
Say it           "B looks faster, by about 4 minutes. But the data also allows no difference."
```

Each team brings its own noise, so the noises add. This is why a difference is always less certain than either average alone.

### Interval 3: paired data

**Five users, page load time before and after a fix.**

| User | Before | After | Drop |
|---|---|---|---|
| 1 | 900 | 850 | 50 |
| 2 | 400 | 370 | 30 |
| 3 | 1,200 | 1,140 | 60 |
| 4 | 650 | 610 | 40 |
| 5 | 500 | 480 | 20 |

```text Solution: use only the last column
Mean drop        200/5                            = 40 ms
sd of drops      squares 100+100+400+0+400 = 1000, /4 = 250, root = 15.8
Standard error   15.8 / sqrt(5)                   = 7.07
Margin           t with 4 df = 2.776,  x 7.07     = 19.6
Interval         40 ± 19.6                        = 20 to 60 ms
```

If you had treated before and after as two separate groups, the standard error would be about 200 ms, and you would see nothing. Users differ from each other far more than the fix changed anything.

### The bootstrap with paper slips

You have five order values: 200, 300, 300, 500, 1,200. What is the uncertainty of the median?

:::walk
1. Write each value on a slip and put the five slips in a bowl.
2. Draw one, note it, **put it back**. Do this five times. Example: 300, 1200, 200, 300, 500.
3. The median of that draw is 300. Write it down.
4. Repeat. Another draw: 500, 1200, 500, 200, 1200, median 500.
5. After thousands of repeats, sort the medians and cut off 2.5% at each end. That is your interval.
:::

Putting the slip back is essential. Without it, every draw would be the same five numbers and the median would never change.

## Going deeper

### Every interval is a set of tests

A 95% interval is the set of values a 5% test would *not* reject. This **duality** explains three things: why "zero is outside the interval" equals "p < 0.05", why Wilson (from the score test) beats Wald for proportions, and how to build an interval for anything you can test.

### Deriving Wilson

Ask which $p$ are within 1.96 standard errors of $\hat p$, using the standard error **at $p$**: $(\hat p - p)^2 \le z^2\,p(1-p)/n$. This is a quadratic in $p$. Its two roots are the Wilson limits, and its centre is

$$\frac{\hat p + z^2/2n}{1 + z^2/n}$$

which is the rate you would get after adding about 2 successes and 2 failures. That is the **plus-four rule**: add two of each, then use the simple formula.

### Bootstrap variants, and when each is right

| Method | Interval | Use |
|---|---|---|
| Percentile | Middle 95% of resampled values | Symmetric, unbiased statistics |
| Basic | $2\hat\theta$ minus the percentiles | Rarely the best choice |
| BCa | Percentiles shifted for bias and skew | Default for skewed statistics |
| Bootstrap-t | Resample $t = (\theta^*-\hat\theta)/SE^*$ | Most accurate for means of skewed data |
| Block | Resample stretches of time | Autocorrelated data |
| Cluster | Resample whole users or stores | Grouped data |

```python boot_compare.py
import numpy as np
rng = np.random.default_rng(79)
truth, n, reps, B = np.exp(0.5), 40, 1500, 999
hit = dict.fromkeys(["normal +/- 1.96 SE", "percentile bootstrap", "bootstrap-t"], 0)
for _ in range(reps):
    x = rng.lognormal(0, 1, n); m, se = x.mean(), x.std(ddof=1) / np.sqrt(n)
    s = x[rng.integers(0, n, (B, n))]; ms = s.mean(1); t = (ms - m) / (s.std(1, ddof=1) / np.sqrt(n))
    q = np.percentile(ms, [2.5, 97.5]); tq = np.percentile(t, [2.5, 97.5])
    hit["normal +/- 1.96 SE"]   += abs(m - truth) <= 1.96 * se
    hit["percentile bootstrap"] += q[0] <= truth <= q[1]
    hit["bootstrap-t"]          += m - tq[1] * se <= truth <= m - tq[0] * se
for k, v in hit.items(): print(f"{k:22} covers the truth {v / reps:.1%}  (want 95%)")
```

The plain bootstrap is not magic: for 40 skewed values it is no better than the normal formula. The bootstrap-t learns the skewness and gets much closer. "I would bootstrap it" is a good answer; naming *which* bootstrap is a better one.

### Intervals after choosing the winner

If you report an interval only for the best of 10 variants, its coverage is below 95%, because the winner's estimate is biased upwards. Fixes: estimate it on fresh data; use simultaneous intervals (Bonferroni: 99.5% each for 10); or shrink towards the overall mean with a hierarchical model.

### Conformal prediction: intervals for any model

To give a black-box model's predictions a guaranteed range:

:::walk
1. Hold out a calibration set the model has not seen.
2. Compute the absolute errors on it.
3. Take their $\lceil 0.95(n+1)\rceil$-th smallest value, $q$.
4. For a new case, report prediction $\pm q$.
:::

This contains the true value at least 95% of the time, for *any* model and *any* distribution, as long as new cases are exchangeable with the calibration set. It is an average guarantee: easy cases may be covered 99% and hard ones 80%, so scale the errors by a difficulty estimate to adapt. It fails under drift, when exchangeability breaks.

## Traps

- **Treating the edges and centre alike.** Values near the middle fit the data better than values near the ends.
- **"Includes zero, so there is no effect."** It means the data cannot rule out zero. An interval of −0.1% to +8% is very different from −0.1% to +0.1%.
- **Many intervals, one claim.** Of 20 separate 95% intervals, about one misses. Adjust if you will pick the most exciting.
- **The interval covers sampling noise only.** Bias, tracking bugs and changing behaviour are outside it.

## Practice

:::qa [Intervals|1] A poll of 400 people shows 52% support. Can the candidate claim a lead?
Margin: $1.96\sqrt{0.52 \times 0.48/400} = 4.9$ points, so 47% to 57%. It includes 50%, so no. To make a 2-point lead clear you need a margin below 2 points: $n = 1.96^2 \times 0.25/0.02^2 \approx 2{,}400$.
:::

:::qa [Intervals|1] You ran a new agent on 50 test cases with zero safety violations. What can you claim?
By the rule of three, the 95% upper limit on the violation rate is about $3/50 = 6\%$ (exactly $1 - 0.05^{1/50} = 5.8\%$). "No violations in 50 runs" is compatible with one in 17. To claim below 0.1% you need about 3,000 clean runs, drawn from realistic inputs.
:::

:::qa [Intervals|2] How does a 99% interval compare with a 95% one, and why not always use 99%?
It is wider, by $2.576/1.96 = 1.31$. More confidence costs precision. A very confident interval may be too wide to act on. Choose the level from the cost of being wrong, and keep it fixed before seeing the data.
:::

:::qa [Intervals|2] How would you put an interval on the p99 latency?
Bootstrap over independent units, or use order statistics: the number of values below the true p99 is binomial$(n, 0.99)$, so a pair of sorted observations brackets it. With $n = 10{,}000$, the count is $9900 \pm 1.96\sqrt{99} \approx 9900 \pm 19.5$, so the interval runs from about the 9,880th to the 9,920th sorted value. Requests from the same user or the same minute are correlated, so I would resample by block.
:::

:::qa [Intervals|3] Why is the chance that a repeat study's estimate falls inside your 95% interval only about 83%?
Your interval is centred on your estimate, which is itself off by one standard error or so. The difference between two independent estimates has standard deviation $\sqrt2$ times the standard error. So the chance is $P(|Z| < 1.96/\sqrt2) = P(|Z| < 1.386) = 83.4\%$.
:::

:::keys Key takeaways
- The confidence level describes the procedure over many repeats.
- Compare groups with an interval for the difference, not by eyeing overlap.
- Use Wilson for rates near 0 or 1 and the rule of three for zero events.
- Bootstrap by the independent unit.
:::

## References

1. Glassdoor. [Meta data scientist interview report](https://www.glassdoor.com/Interview/Meta-Interview-E40772-RVW25165125.htm). Lists "How would you explain a confidence interval to a business-person?"
2. SciPy. [scipy.stats.bootstrap](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html). The library function with percentile, basic and BCa methods.
