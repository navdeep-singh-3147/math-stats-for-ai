eb: Probability · 4 of 8
title: The distributions
lead: You need about a dozen distributions. Do not memorise formulas first. Learn the story each one tells, because the interview question gives you the story and expects you to name the distribution.
meta: Runnable: overdispersion.py | 1 simulator
---
## The question behind this page

Your support queue gets 4 tickets an hour on average. What is the chance of 10 or more in the next hour? And if the logs show that such hours happen nine times more often than the formula says, what does that tell you? The first is a Poisson calculation. The second, noticing that the story does not fit, is what the job needs.

## The map

Everything starts from one yes/no trial. Follow the arrows to see how each distribution comes from another. The two boxes at the bottom right, chi-square and t, are built from the normal.

:::flow How the distributions connect. Click a box for its story.
n be b 20 20 130 56 | Bernoulli(p) | one yes/no | A single trial: did this visitor convert? Mean p, variance p(1−p), largest at p = 0.5.
n bi b 210 20 150 56 | Binomial(n, p) | successes in n | Conversions among n independent visitors with the same p. Mean np, variance np(1−p).
n no t 430 20 140 56 | Normal(μ, σ²) | sums, averages | The limit of sums of many small independent parts.
n ln t 620 20 125 56 | Lognormal | products | If log X is normal, X is lognormal: prices, incomes, latencies, session lengths.
n ge a 20 130 130 56 | Geometric(p) | tries to first yes | Mean 1/p. The only discrete distribution without memory.
n po a 210 130 150 56 | Poisson(λ) | events per period | The binomial when n is large and p is small, with np = λ. Mean λ, variance λ.
n ex a 430 130 140 56 | Exponential(λ) | time to next event | Gaps between Poisson events. Mean 1/λ, standard deviation 1/λ. Without memory.
n ga a 620 130 125 56 | Gamma(k, λ) | time to k-th | The sum of k independent exponentials. Mean k/λ.
n nb r 20 240 130 56 | Neg. binomial | tries to r-th yes | The sum of r geometrics. Also a Poisson whose rate varies between units, so it fits over-dispersed counts.
n bt r 210 240 150 56 | Beta(a, b) | unknown rate | Uncertainty about a probability. The matching prior for binomial data.
n ch r 430 240 140 56 | Chi-square(k) | sum of k squares | The sum of k squared standard normals. The distribution of sample variances and of count-table tests.
n tt r 620 240 125 56 | t(k) | estimated σ | A normal divided by an estimated standard deviation. Heavier tails, approaching the normal as k grows.
e be bi add n
e bi no n large
e no ln exp
e be ge repeat
e bi po rare
e po ex gaps
e ex ga add k
e ge nb add r
:::

## Which story am I hearing?

| Words in the question | Distribution | Mean | Variance |
|---|---|---|---|
| "out of 500 users, how many" | Binomial | $np$ | $np(1-p)$ |
| "how many per hour / page / day" | Poisson | $\lambda$ | $\lambda$ |
| "how many attempts until" | Geometric (counting the success) | $1/p$ | $(1-p)/p^2$ |
| "how long until the next" | Exponential | $1/\lambda$ | $1/\lambda^2$ |
| "drawn without replacement" | Hypergeometric | $nK/N$ | binomial variance $\times \frac{N-n}{N-1}$ |
| "anywhere in the range, equally" | Uniform$(a,b)$ | $\frac{a+b}{2}$ | $\frac{(b-a)^2}{12}$ |
| "total or average of many" | Normal | $\mu$ | $\sigma^2$ |
| "the true rate itself is uncertain" | Beta | $\frac{a}{a+b}$ | $\frac{ab}{(a+b)^2(a+b+1)}$ |
| "a few huge, most small" | Lognormal or Pareto | above the median | may be infinite (Pareto) |

:::sim distSim | Simulator · Distribution explorer | change the parameters and watch mean and variance
:::

## Binomial: conversions

$$P(X = k) = \binom{n}{k} p^k (1-p)^{n-k}$$

It needs four things: a fixed number of trials, two outcomes, the same $p$ each time, and independence. Check them against your data. Ten page views by one person are not ten independent trials.

```text Example: mean, spread and a quick estimate
10,000 visitors, 5% conversion.
Mean        10,000 x 0.05                 = 500
Std dev     sqrt(10,000 x 0.05 x 0.95)    = 21.8
So a normal day is about 500 ± 44 (two standard deviations): 456 to 544.
A day with 430 conversions is 3.2 standard deviations low. Investigate.
```

"What is the variance of the binomial?" is a literal question in some screens. Derive it: each trial has variance $p(1-p)$, the trials are independent, so $n$ of them have $np(1-p)$.

## Poisson: events in a period

$$P(X = k) = \frac{e^{-\lambda}\lambda^k}{k!}$$

It arises when many people could each cause an event, each with a tiny chance, independently. Useful facts:

- **Zero events** has probability $e^{-\lambda}$. This is the piece interviews use most.
- **Rates scale.** 4 per hour is 2 per half hour.
- **Sums stay Poisson.** Independent streams of 3 and 5 per hour merge into 8 per hour.
- **Splitting works too.** If each ticket is urgent with probability 0.25, the urgent ones alone are Poisson with rate $4 \times 0.25 = 1$, independent of the others.

```text Example: the shooting star question
"The chance of seeing at least one shooting star in an hour is 84%.
 What is the chance in 30 minutes?"

P(none in 1 hour) = 0.16 = e^(-λ)
P(none in ½ hour) = e^(-λ/2) = sqrt(0.16) = 0.40
P(at least one in ½ hour) = 0.60                        not 42%
```

### When counts are too spread out

Poisson has mean equal to variance. Real counts usually have more variance, because the rate itself changes between users, days or pages. This is **overdispersion**. The code below creates tickets whose hourly rate varies, with the same average of 4.

```python overdispersion.py
import numpy as np
from scipy import stats
rng = np.random.default_rng(1)

hours = 200_000
steady  = rng.poisson(4, hours)
rate    = rng.gamma(shape=2, scale=2, size=hours)        # rate varies by hour, average 4
bursty  = rng.poisson(rate)                              # this mixture is a negative binomial

for name, x in [("steady rate", steady), ("varying rate", bursty)]:
    print(f"{name:13} mean {x.mean():.2f}  variance {x.var():5.2f}  P(10 or more) {np.mean(x >= 10):.4f}")
print(f"Poisson formula, P(10 or more) = {stats.poisson.sf(9, 4):.4f}")
```

Both streams average 4 an hour. The bursty one has three times the variance, and hours with 10 or more tickets are more than nine times as common. If you staff for the Poisson number, you will be short many times a week. The usual fix is a **negative binomial** model.

## Geometric and exponential: waiting without memory

**Memoryless** means the past gives no information about the remaining wait:

$$P(T > s + t \mid T > s) = P(T > t)$$

If a server fails at a constant random rate with a mean of 100 hours, then after 100 hours without failure the expected remaining life is still 100 hours. It is not "due".

```text Example: which waiting question is this?
Buses come exactly every 10 minutes. You arrive at a random time.
   Wait is uniform on 0 to 10.                      Mean 5 minutes
Buses come as a Poisson process, 10 minutes apart on average.
   Wait is exponential, whatever has passed.        Mean 10 minutes
```

The second result is the **inspection paradox**: a random arrival is more likely to land inside a long gap than a short one. For the same reason, the average class size reported by students is larger than the average reported by the college, and users who are online now have longer sessions than users in general.

:::warn When to doubt "memoryless"
Ask whether age matters. Hardware wears out and customers become more loyal with time, so their hazard, meaning the chance of the event right now given that it has not happened yet, is not constant. The Weibull distribution lets the hazard rise or fall. See [survival analysis](#time-series).
:::

## Normal

$$f(x) = \frac{1}{\sigma\sqrt{2\pi}}\exp\!\left(-\frac{(x-\mu)^2}{2\sigma^2}\right)$$

To answer any normal question, convert to a **z-score**, $z = (x - \mu)/\sigma$: how many standard deviations from the mean.

| $z$ | $P(Z < z)$ | Use |
|---|---|---|
| 1.00 | 0.841 | 68% within ±1 |
| 1.28 | 0.900 | 90th percentile |
| 1.645 | 0.950 | one-sided 5% |
| 1.96 | 0.975 | two-sided 5%, 95% interval |
| 2.576 | 0.995 | two-sided 1% |
| 3.00 | 0.99865 | "three sigma" |

Know these six by heart. Two more facts: sums of independent normals are normal, and $0.84$ is the z-value behind "80% power".

```text Example: a z-score by hand
Response times: mean 200 ms, standard deviation 50 ms, roughly normal. SLA 300 ms.
z = (300 - 200) / 50 = 2           P(Z > 2) = 2.3%
For the MEAN of 25 requests to exceed 220 ms:
z = (220 - 200) / (50 / sqrt(25)) = 2         also 2.3%
```

Then add the caveat: latencies are nearly always skewed right, so the normal tail understates slow requests. Use the empirical percentile.

## Heavy tails: when averages mislead

Some quantities, such as revenue per user, file sizes, followers and losses, have rare values large enough to dominate the total. In a **lognormal**, the logarithm is normal. In a **Pareto** (power law), $P(X > x) = (x_m/x)^\alpha$, and for $\alpha \le 2$ the variance is infinite.

```text Example: what a heavy tail does to a revenue metric
Order values are lognormal: median ₹800, sigma of the log = 1.2
Mean     = 800 x e^(1.2²/2) = 800 x 2.05        = ₹1,644
The mean is twice the median, and the top few orders decide whether today "grew".

What to do: report median and percentiles, cap extreme values (winsorise),
or analyse the log if a ratio is what you care about.
```

:::say Say it in the interview: "when would you use Poisson instead of binomial?"
"Binomial when I have a fixed number of trials and count successes, such as 40 buyers out of 1,000 visitors. Poisson when I count events in a window and there is no natural 'number of trials', such as tickets per hour. They meet when the number of trials is large and the chance is small: 10,000 visitors at 0.04% is almost exactly Poisson with rate 4. With Poisson I would always compare the mean and variance, because real counts are usually overdispersed and then I would use a negative binomial."
:::

## Worked by hand

One complete question for each distribution you are most likely to meet.

### Binomial: exactly 2 of 5

**A sales call succeeds 20% of the time. What is the chance of exactly 2 successes in 5 calls?**

```text Solution
One particular order, such as S S F F F:   0.2 x 0.2 x 0.8 x 0.8 x 0.8 = 0.2² x 0.8³ = 0.02048
How many orders have 2 S and 3 F?          C(5,2) = 10
Answer                                     10 x 0.02048 = 20.5%
```

The formula is only this: (chance of one order) × (number of orders).

### Geometric: how long to wait

**Each candidate is suitable with probability 10%. What is the chance of needing more than 15 interviews?**

"More than 15" means the first 15 all failed: $0.9^{15} = 20.6\%$. The average wait is $1/0.1 = 10$. So planning for the average leaves you short one time in five.

### Hypergeometric: without putting back

**A batch of 20 has 4 faulty units. You test 5. What is the chance that you find none?**

```text Solution
Good units 16. Choose all 5 from them:   C(16,5) / C(20,5) = 4368 / 15504 = 28.2%
With a huge batch at the same 20% rate:  0.8^5 = 32.8%       (binomial)
Not putting back matters when you sample a large part of the batch.
```

### Exponential: time until

**A server fails on average once in 40 days. What is the chance that it survives 30 days?**

$P(T > 30) = e^{-30/40} = 47.2\%$. The *median* life is $40 \times \ln 2 = 27.7$ days, shorter than the average, because a few long lives pull the average up.

### Normal: both directions

**Weights of packets are normal with mean 500 g and standard deviation 8 g.**

```text Forward: from a value to a probability
P(under 490 g)?     z = (490 - 500) / 8 = -1.25     P(Z < -1.25) = 10.6%

Backward: from a probability to a value
Which weight do only 5% fall below?    z for the lowest 5% = -1.645
weight = 500 + (-1.645) x 8 = 486.8 g

Between two values
P(492 to 508)?      z from -1 to 1                  = 68.3%
```

The backward question is the one used for setting limits, thresholds and stock levels. Turn the probability into $z$, then use value = mean + $z$ × sd.

### Poisson: more than one way to ask

**A page gets 2 errors an hour on average.**

```text Solution
P(exactly 0)           e^(-2)                        = 13.5%
P(exactly 1)           2 x e^(-2)                    = 27.1%
P(2 or more)           1 - 13.5% - 27.1%             = 59.4%
P(none in 3 hours)     rate becomes 6:  e^(-6)       = 0.25%
```

Always change the rate to match the time window before using the formula.

## Going deeper

### From binomial to Poisson, step by step

Split an hour into $n$ tiny slots, each with an event with probability $\lambda/n$. Then

$$\binom nk\left(\frac\lambda n\right)^k\left(1-\frac\lambda n\right)^{n-k} \to \frac{\lambda^k}{k!}e^{-\lambda}$$

because $\binom nk / n^k \to 1/k!$ and $(1-\lambda/n)^n \to e^{-\lambda}$. The error is small: the two distributions differ by at most about $\lambda^2/n$ in the probability of any event. With $n = 10{,}000$ and $\lambda = 4$, that is 0.0016.

### Moment generating functions: one tool for sums

$M_X(t) = E[e^{tX}]$ has two uses. Its derivatives at 0 give the moments: $M'(0) = E[X]$, $M''(0) = E[X^2]$. And for independent variables, $M_{X+Y} = M_X M_Y$, so it identifies the distribution of a sum.

```text Example: prove that independent Poissons add up
M for Poisson(a) is exp(a(e^t - 1)).
Product for a and b:  exp((a + b)(e^t - 1)),  which is the M of Poisson(a + b).   Done.

The same one-line argument gives:
Normals add:  N(m1, s1²) + N(m2, s2²)  =  N(m1 + m2, s1² + s2²)
Gammas with the SAME rate add their shapes.   Binomials with the SAME p add their n.
```

### The negative binomial, properly

If the rate varies between units as a Gamma with mean $\mu$ and shape $k$, the counts have

$$\text{variance} = \mu + \frac{\mu^2}{k}$$

A small $k$ means very uneven units. You can estimate $k$ from data by solving for it: in the ticket example above, $12.02 = 3.99 + 3.99^2/k$ gives $k = 1.98$, and the simulation used 2.

```text Example: why customers' purchase counts are misread
Average 2 orders a month, k = 0.5 (very uneven customers)
Poisson says      P(0 orders) = e^(-2)               = 13.5%
Neg. binomial     P(0 orders) = (k/(k+μ))^k = 0.2^0.5 = 44.7%
If 45% placed no order, that does not mean 45% have churned.
And a customer with 6 orders this month should be forecast lower next month:
   (k + 6)/(k + μ) x μ = 6.5/2.5 x 2 = 5.2
```

The last line is a Bayesian update with a Gamma prior, and it is the engine inside "buy till you die" customer-value models.

### Extreme values: the maximum has its own limit theorem

Averages tend to a normal. Maxima do not. For light-tailed data (normal, exponential), the maximum of $n$ values tends to a **Gumbel** distribution and grows slowly, like $\ln n$ for exponentials. For power laws it tends to a **Fréchet** and grows like $n^{1/\alpha}$.

```text Example: worst latency in a day
Exponential latencies, mean 100 ms. Typical maximum = 100 x ln(n)
   10,000 requests       921 ms
   1,000,000 requests    1,382 ms         100x more traffic, only 1.5x worse
Pareto tail with α = 2, minimum 50 ms. Typical maximum = 50 x sqrt(n)
   10,000 requests       5,000 ms
   1,000,000 requests    50,000 ms        10x worse
```

Knowing which tail you have decides whether scaling up makes your worst case a nuisance or an outage. To check, plot $\log P(X > x)$ against $\log x$: a power law gives a straight line, a lognormal bends down.

### Simpler than it looks: the t, chi-square and F family

All three come from standard normals $Z_i$. Chi-square: $\sum_{i=1}^k Z_i^2$. t: $Z/\sqrt{\chi^2_k/k}$. F: the ratio of two chi-squares, each over its degrees of freedom. So $t_k^2 = F_{1,k}$, and an ANOVA with two groups gives the same p-value as the equal-variance t-test.

## Traps

- **"The data is large so it is normal."** The *average* becomes approximately normal. The data keeps its own shape.
- **Mixing up rate and scale.** An exponential with rate 2 per hour has mean ½ hour. SciPy uses `scale = 1/rate`.
- **Two geometrics.** Some books count failures before the success (mean $(1-p)/p$), others count tries including it (mean $1/p$). Say which.
- **Assuming a normal tail for risk.** A "six sigma day" in markets happens far more often than a normal predicts.

## Practice

:::qa [Distributions|1] A page gets 3 errors per day on average. What is the chance of a day with no errors? Of a week with no errors?
Poisson. One day: $e^{-3} = 5.0\%$. One week: $e^{-21} \approx 7.6 \times 10^{-10}$. If your error log shows a clean week, suspect the logging before celebrating.
:::

:::qa [Distributions|1] $X$ is uniform on 0 to 1. What are its mean and variance?
Mean 1/2. $E[X^2] = \int_0^1 x^2 dx = 1/3$, so the variance is $1/3 - 1/4 = 1/12$.
:::

:::qa [Distributions|2] Average time on page is 4 minutes and the standard deviation is 8 minutes. What does that say about the distribution?
Times cannot be negative, so with a standard deviation twice the mean the distribution must be heavily skewed right. An exponential would have them equal, so this has an even heavier tail. The median is probably far below 4. I would report percentiles and consider a lognormal model.
:::

:::qa [Distributions|2] Two servers have independent exponential times to failure with rates $\lambda_1$ and $\lambda_2$. What is the distribution of the first failure, and which one fails first?
$P(\min > t) = e^{-\lambda_1 t}e^{-\lambda_2 t}$, so the minimum is exponential with rate $\lambda_1 + \lambda_2$. Server 1 fails first with probability $\lambda_1/(\lambda_1+\lambda_2)$. If the mean lifetimes are 100 and 50 hours, the first failure comes after $1/(0.01+0.02) = 33$ hours on average, and server 2 is the culprit two times out of three.
:::

:::qa [Distributions|2] How do you check whether data is normal? Do you need to?
Look at a Q-Q plot, which plots the data's quantiles against normal quantiles and should be a straight line. Tests such as Shapiro-Wilk exist, but with a large sample they reject for trivial departures, and with a small one they miss real ones. Usually you do not need normal data. A t-test needs a roughly normal *mean*, which the central limit theorem gives for moderate $n$, unless the data is extremely skewed.
:::

:::qa [Distributions|3] Emails arrive as a Poisson process at 6 per hour. Exactly 3 arrived in the last hour. What is the chance all 3 came in the first 20 minutes?
Given the count, the arrival times are independent and uniform over the hour. Each lands in the first third with probability 1/3, so $(1/3)^3 = 1/27$. The rate of 6 does not matter, because conditioning on the count removes it.
:::

:::keys Key takeaways
- Match the story, then write the formula.
- Poisson: zero events is $e^{-\lambda}$, and variance above the mean signals a varying rate.
- Exponential waits have no memory. A random observer lands in long gaps.
- Know $z$ = 1.28, 1.645, 1.96, 2.576 and the 68-95-99.7 rule.
:::

## References

1. Blitzstein and Hwang. [Introduction to Probability](http://probabilitybook.net). Chapters 3, 5 and 8 introduce each distribution through its story, the approach used here.
2. Glassdoor. [Meta interview report](https://www.glassdoor.com/Interview/Meta-Interview-E40772-RVW25165125.htm). A candidate recalls being asked for the variance of the binomial distribution.
