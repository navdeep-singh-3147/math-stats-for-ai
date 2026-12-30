eb: Probability · 6 of 8
title: Limit theorems and bounds
lead: Why averages settle down, why they look normal, how fast, and when neither is true. Also the inequalities that give guarantees when you know almost nothing about the distribution.
meta: Runnable: clt_rates.py | 1 simulator
---
## The question behind this page

Interviewers ask "what is the central limit theorem?" and then "so when does it fail?" The first answer is in every blog. The second decides whether your revenue A/B test can be trusted.

## Law of large numbers: averages settle

If you average independent values from the same distribution with a finite mean, the average gets as close as you like to the true mean as $n$ grows.

It does **not** say that luck balances out. After 10 heads in a row, the coin does not owe you tails. The early excess is diluted by later flips, not cancelled.

```text Example: diluted, not cancelled
You start with 10 heads in 10 flips: 5 more heads than expected.
After 1,000 more fair flips: still about 5 more heads than expected.
Share of heads: 510/1010 = 50.5%      (it was 100%)
After 100,000 more:  50,010/100,010 = 50.005%
The share converges while the count of extra heads does not shrink at all.
```

## Central limit theorem: averages look normal

If the values also have a finite variance $\sigma^2$, the average of $n$ of them is approximately normal, whatever the original shape:

$$\bar X \approx N\!\left(\mu,\ \frac{\sigma^2}{n}\right)$$

The quantity $\sigma/\sqrt n$ is the **standard error**: the typical distance between your sample average and the truth. It is the most used number in applied statistics.

:::sim cltSim | Simulator · The distribution of an average | 3,000 averages of n values
:::

Try three things. Set order values to $n = 1$, then raise $n$ and watch the right tail shrink slowly. Set conversion at 5% with $n = 20$ and see that the normal curve is a poor fit. Then choose Cauchy and see that averaging does nothing.

### Why $\sqrt n$ matters

:::walk
1. Variances of independent values add, so the variance of a sum of $n$ is $n\sigma^2$.
2. The average divides the sum by $n$, which divides the variance by $n^2$. That leaves $\sigma^2/n$.
3. The standard deviation is the square root: $\sigma/\sqrt n$.
4. So to halve your error you need **four times** the data, and for one more decimal digit, a hundred times.
:::

## How large must n be?

"30" is a rule for mild distributions. What matters is **skewness**, which measures how lopsided the data is. The skewness of an average falls like $\text{skew}/\sqrt n$, so a highly skewed metric needs a very large $n$. The code checks how often a "95%" interval really contains the truth.

```python clt_rates.py
import numpy as np
rng = np.random.default_rng(5)

def coverage(draw, truth, n, reps=4000):
    hits = 0
    for _ in range(reps):
        x = draw(n)
        half = 1.96 * x.std(ddof=1) / np.sqrt(n)
        hits += abs(x.mean() - truth) <= half
    return hits / reps

cases = {
    "exponential (skew 2)":        (lambda n: rng.exponential(1, n), 1.0),
    "lognormal, sigma 1 (skew 6)": (lambda n: rng.lognormal(0, 1, n), np.exp(0.5)),
    "revenue: 2% buy, lognormal":  (lambda n: (rng.random(n) < .02) * rng.lognormal(7, 1, n), .02 * np.exp(7.5)),
}
print(f"{'real coverage of a 95% interval':32}" + "".join(f"{'n=' + str(n):>9}" for n in (30, 200, 2000, 10000)))
for name, (draw, truth) in cases.items():
    print(f"{name:32}" + "".join(f"{coverage(draw, truth, n):9.3f}" for n in (30, 200, 2000, 10000)))
```

At $n = 30$, revenue per user is badly wrong: about half of those samples contain no buyers at all. By 10,000 users it is close to 95%. Say this when asked if a t-test is valid for revenue: yes at the scale of a typical A/B test, no for a small pilot.

## When the theorem does not apply

| Assumption | How it fails | What happens | What to do |
|---|---|---|---|
| Finite variance | Power laws with $\alpha \le 2$, ratios with a denominator near zero | The average never settles into a normal | Medians, capping, log scale |
| Independence | Many rows per user, time series, network effects | The average is still roughly normal, but the standard error is far too small | Aggregate to the independent unit, clustered or block methods |
| Same distribution | Trends, mixtures | The average converges to something, perhaps not what you want | Stratify, or model the change |
| Enough data | Rare events, high skew | One tail is wrong | Exact tests, bootstrap, larger $n$ |

The second row is the one that hurts in practice. Too small a standard error produces confident wrong decisions.

## The delta method: standard errors of functions

If you know the standard error of $\bar X$ and want the standard error of $g(\bar X)$, approximate $g$ by a straight line near the mean:

$$\mathrm{SE}\big(g(\bar X)\big) \approx |g'(\mu)|\;\mathrm{SE}(\bar X)$$

```text Example: interval for a log conversion rate
n = 10,000, p = 0.05.   SE(p) = sqrt(0.05 x 0.95 / 10,000) = 0.00218
g(p) = ln p, so g'(p) = 1/p = 20
SE(ln p) = 20 x 0.00218 = 0.0436      i.e. about 4.4% relative error
```

The two-variable version gives the variance of a **ratio** such as clicks per view, where both the top and the bottom are random. It is the standard tool for ratio metrics in A/B tests [[2]], and it is worked through on [the hard parts page](#ab-advanced).

## Bounds: guarantees with little information

| Inequality | You know | You get |
|---|---|---|
| **Markov** | $X \ge 0$ and its mean | $P(X \ge a) \le E[X]/a$ |
| **Chebyshev** | mean and variance | $P(\lvert X - \mu\rvert \ge k\sigma) \le 1/k^2$ |
| **Hoeffding** | independent values in $[0,1]$ | $P(\lvert\bar X - \mu\rvert \ge t) \le 2e^{-2nt^2}$ |
| **Union bound** | separate probabilities | $P(\text{any of } m) \le \sum P_i$, no independence needed |
| **Jensen** | $g$ curves upward | $E[g(X)] \ge g(E[X])$ |

```text Example: how many labelled examples to know accuracy within 3 points, 95% sure?
Hoeffding (no assumptions):  2 e^(-2n(0.03)²) <= 0.05   ->  n >= ln(40) / 0.0018 = 2,050
Normal approximation:        n = (1.96)² x 0.25 / 0.03²                          = 1,068
The guarantee that holds for any distribution costs about twice the data.
```

The union bound is where Bonferroni correction comes from. If you want the chance of *any* false alarm across 20 tests to stay under 5%, run each at 0.25%.

:::say Say it in the interview: "explain the central limit theorem"
"If I take many independent observations and average them, that average behaves like a draw from a normal distribution centred on the true mean, with a spread of sigma over root n, even when the raw data is not normal at all. That is what lets me put a confidence interval on the conversion rate or on mean revenue. It needs independence and finite variance. In practice I worry about two failures: many rows from the same user, which makes the error bars too narrow, and very skewed metrics such as revenue, where I need thousands of users before the approximation is good."
:::

## Worked by hand

### Will the total exceed the capacity?

**A lift carries at most 1,000 kg. People's weights average 70 kg with standard deviation 12 kg. 13 people enter. What is the chance of overload?**

:::walk
1. **Mean of the total**: 13 × 70 = 910 kg.
2. **Standard deviation of the total**: variances add, so √13 × 12 = 43.3 kg. It is *not* 13 × 12.
3. **z-score**: (1,000 − 910)/43.3 = 2.08.
4. **Probability**: $P(Z > 2.08) = 1.9\%$.
5. **Say the assumption**: people's weights are independent. If a rugby team enters, this fails.
:::

Weights need not be normal for this to work. The total of 13 is close enough, by the central limit theorem.

### Average or total: which formula?

| Question is about | Mean | Standard deviation |
|---|---|---|
| One value | $\mu$ | $\sigma$ |
| The **average** of $n$ | $\mu$ | $\sigma/\sqrt n$, shrinks |
| The **total** of $n$ | $n\mu$ | $\sqrt n\,\sigma$, grows |

```text Example: order values with mean ₹500 and sd ₹300
One order above ₹600?                 z = 100/300 = 0.33          37%   (if roughly normal)
Average of 100 orders above ₹600?     z = 100/30  = 3.33           0.04%
Total of 100 orders above ₹55,000?    z = 5,000/3,000 = 1.67       4.8%
```

### The half-step for counts

A count jumps from 45 to 46, while the normal curve is smooth. Adding half a step makes the match much better. This is the **continuity correction**.

```text Example: 100 fair flips, 60 or more heads
Mean 50, sd 5
Without the half:   z = (60 - 50)/5   = 2.0      2.3%
With the half:      z = (59.5 - 50)/5 = 1.9      2.9%
Exact answer:                                    2.8%
```

### How many samples do I need? Turn it around

You want the average delivery time to within 2 minutes, 95% sure. A pilot gave a standard deviation of 12 minutes.

```text Solution
Margin = 1.96 x sd / sqrt(n)
2 = 1.96 x 12 / sqrt(n)   ->   sqrt(n) = 11.76   ->   n = 138.3, round up to 139
For a margin of 1 minute: 4 times as many, 554.
```

## Going deeper

### A proof sketch of the central limit theorem

:::walk
1. Standardise, so each $X_i$ has mean 0 and variance 1. Let $S_n = \sum X_i/\sqrt n$.
2. The moment generating function of $S_n$ is $M(t/\sqrt n)^n$, because independent parts multiply.
3. Near zero, $M(s) \approx 1 + \frac{s^2}{2}$: the mean is 0 and the second moment is 1.
4. So $M(t/\sqrt n)^n \approx \left(1 + \frac{t^2}{2n}\right)^n \to e^{t^2/2}$.
5. That is the moment generating function of a standard normal.
:::

Step 3 shows what is used: only the mean and variance survive, and everything else about the shape fades. The first term to fade is skewness, at rate $1/\sqrt n$.

### How fast? A rule you can use

The error in the normal approximation is at most about $\frac{0.47\,E|X-\mu|^3}{\sigma^3\sqrt n}$ (Berry-Esseen). A practical version, from experiment design, is to require at least $355 \times \text{skewness}^2$ units per group before trusting a 95% interval on a mean.

```text Example: how many users before a t-test on revenue is safe?
Signups (rate 10%)      skewness = (1-2p)/sqrt(p(1-p)) = 0.8/0.3 = 2.7    355 x 7.1  = 2,500
Purchases (rate 1%)     skewness = 0.98/0.0995 = 9.85                    355 x 97   = 34,400
Revenue, skewness 30                                                      355 x 900  = 320,000
Capping revenue at the 99.9th percentile can bring 30 down to 8          355 x 64   = 22,700
```

Capping changes the question a little, and makes the test trustworthy with a fraction of the users.

### Deriving Chebyshev and Hoeffding from one idea

**Markov** is one line: if $X \ge 0$, then $X \ge a \cdot 1_{X \ge a}$, so $E[X] \ge a\,P(X \ge a)$. Every other bound applies Markov to a cleverly chosen quantity.

- Apply it to $(X-\mu)^2$ and you get **Chebyshev**.
- Apply it to $e^{sX}$ and choose the best $s$, and you get **Chernoff** bounds, of which **Hoeffding** is the version for bounded variables. The exponential is what makes the tail fall like $e^{-2nt^2}$ and not like $1/(nt^2)$.

```text Example: the same question with three bounds
1,000 fair flips. How likely are 600 or more heads?
Markov       500/600                          <= 0.83
Chebyshev    250/100²                         <= 0.025
Hoeffding    e^(-2 x 1000 x 0.1²) = e^(-20)   <= 0.000000002
Exact                                          = 0.0000000001
```

This difference is why learning theory uses Hoeffding. With $M$ models and the union bound, all validation scores are within $\epsilon$ of the truth with probability $1-\delta$ once $n \ge \frac{\ln(2M/\delta)}{2\epsilon^2}$. The number of models enters only through a logarithm: trying 1,000 models rather than 10 needs only about 1.8 times the validation data.

### Second-order delta method

When $g'(\mu) = 0$, the linear approximation vanishes and you need the next term. It also gives the **bias** of a transformed average:

$$E[g(\bar X)] \approx g(\mu) + \frac{g''(\mu)}{2}\cdot\frac{\sigma^2}{n}$$

```text Example: the bias of 1/mean
Conversions per order average μ = 2 with sd 2, n = 25. You report 1/X̄.
g'' (μ) = 2/μ³ = 0.25,  σ²/n = 0.16
Bias = 0.25/2 x 0.16 = +0.02 on a true value of 0.50, about 4% too high.
Small-sample ratios are biased, not just noisy.
```

## Traps

- **"With enough data, the data becomes normal."** Only the sampling distribution of the average does.
- **Confusing standard deviation with standard error.** Standard deviation describes people. Standard error describes your estimate, and shrinks with $n$.
- **Using $n$ = rows.** Use the number of independent units.
- **Believing that a long run of losses must turn.** That is the gambler's fallacy.

## Practice

:::qa [Limit theorems|1] What is the difference between standard deviation and standard error?
Standard deviation measures how much individual values vary, and does not shrink as you collect more. Standard error measures how much the *sample mean* would vary between repeated samples: $s/\sqrt n$. With order values that have a standard deviation of ₹500, a sample of 100 orders gives a standard error of ₹50.
:::

:::qa [Limit theorems|2] You flip a coin 1,000 times and get 550 heads. Is it fair?
Under fairness the count has mean 500 and standard deviation $\sqrt{1000 \times 0.25} = 15.8$. So $z = 50/15.8 = 3.16$, a two-sided p-value of about 0.0016. This is strong evidence against fairness. But if you were given a coin from someone's pocket, your prior that it is biased is tiny, so you might still think it is probably fair. Offering both views is a strong answer.
:::

:::qa [Limit theorems|2] Two hospitals: one has 15 births a day, the other 45. Which has more days on which over 60% of babies are boys?
The smaller one. The standard error of a proportion is $0.5/\sqrt n$, which is 12.9 points for 15 births and 7.5 for 45. Small samples produce extreme rates in both directions. That is why the best *and* worst schools, stores or counties in a ranking are usually the small ones.
:::

:::qa [Limit theorems|3] Your metric is a ratio of two averages and the denominator is often near zero. What goes wrong and what would you do?
The ratio's distribution becomes heavy-tailed (a ratio of two centred normals is Cauchy), so the delta method and t-tests fail. I would redefine the metric, for example as total numerator over total denominator, use Fieller intervals or a bootstrap over users, or model the numerator with the denominator as a covariate.
:::

:::qa [Limit theorems|3] Why does the bootstrap fail for the maximum of a sample?
The bootstrap resamples the observed values, so it can never produce a value above the sample maximum, and the resampled maximum equals it with probability $1 - (1-1/n)^n \to 63\%$. The true sampling distribution is nothing like that. The bootstrap works for smooth functions of averages, and fails for extremes, very heavy tails and parameters on a boundary.
:::

:::keys Key takeaways
- Averages converge at rate $1/\sqrt n$. Four times the data halves the error.
- The theorem is about averages, and needs independence and finite variance.
- Skewed metrics need thousands of units, not 30.
- Hoeffding and the union bound give distribution-free guarantees.
:::

## References

1. Blitzstein and Hwang. [Introduction to Probability](http://probabilitybook.net). Chapter 10, "Inequalities and limit theorems".
2. Deng, Knoblich and Lu. [Applying the delta method in metric analytics](https://arxiv.org/abs/1803.06336). KDD 2018. Four worked uses from Microsoft's experimentation platform, including ratio and quantile metrics.
