eb: Statistics · 7 of 11
title: Bayesian inference
lead: Treat the unknown as uncertain, start with what you knew, and update with data. This page covers conjugate updates you can do by hand, how to choose a prior, Bayesian A/B decisions, hierarchical models, and how to answer "Bayesian or frequentist?" without starting a war.
meta: Runnable: bayes_ab.py | 1 simulator
---
## The question behind this page

A new ad has 2 clicks from 20 views, a rate of 10%. An old ad has 500 clicks from 10,000, a rate of 5%. Which do you show? Ranking by raw rate puts the lucky newcomer first. You know from history that ads rarely reach 10%. Bayesian inference is the method for using that knowledge in a controlled way.

## The one formula

$$\underbrace{p(\theta \mid \text{data})}_{\text{posterior}} \;\propto\; \underbrace{p(\text{data} \mid \theta)}_{\text{likelihood}} \times \underbrace{p(\theta)}_{\text{prior}}$$

- **Prior**: what you believe about the parameter before this data, written as a distribution.
- **Likelihood**: how well each parameter value explains the data.
- **Posterior**: your updated belief. Everything you report comes from it.

$\propto$ means "proportional to": the constant only makes the total 1.

## Conjugate pairs: updating by addition

A prior is **conjugate** when the posterior stays in the same family. Then an update is simple arithmetic.

| Data | Prior | Posterior | Read the prior as |
|---|---|---|---|
| $k$ successes in $n$ | Beta$(a, b)$ | Beta$(a+k,\ b+n-k)$ | $a$ earlier successes, $b$ failures |
| $n$ counts totalling $S$ | Gamma$(\alpha, \beta)$ | Gamma$(\alpha+S,\ \beta+n)$ | $\alpha$ events in $\beta$ periods |
| Normal, known $\sigma^2$ | Normal$(\mu_0, \tau^2)$ | Normal, precision-weighted mean | An earlier measurement |
| Categories | Dirichlet$(\alpha_i)$ | Dirichlet$(\alpha_i + \text{count}_i)$ | Earlier counts per category |

```text Example: the two ads
History: ad click rates average 5%, and most lie between 2% and 9%.
Beta(6, 114) has mean 5% and about that spread. It acts like 120 earlier views.

New ad   6 + 2   = 8      114 + 18   = 132       mean 8/140       = 5.7%
Old ad   6 + 500 = 506    114 + 9500 = 9614      mean 506/10120   = 5.0%

The new ad's 10% has been pulled to 5.7%. It is slightly ahead, with great uncertainty,
so it deserves more traffic, not a coronation.
```

The posterior mean is a weighted average of the prior mean and the data:

$$\frac{a+k}{a+b+n} = \frac{a+b}{a+b+n}\cdot\underbrace{\frac{a}{a+b}}_{\text{prior mean}} + \frac{n}{a+b+n}\cdot\underbrace{\frac{k}{n}}_{\text{data}}$$

As $n$ grows, the data's weight goes to 1. With enough data, reasonable people with different priors end up agreeing.

:::sim betaSim | Simulator · Prior meets data | dashed: prior, green: posterior
:::

## Choosing a prior

:::walk
1. **Use history.** Fit a Beta to past campaigns' rates. This is called empirical Bayes and is easy to defend.
2. **If you have none, be weakly informative.** Rule out nonsense (a 90% click rate) without deciding the answer.
3. **Count its strength.** Beta(6, 114) is worth 120 observations. Would you give your experience that much weight?
4. **Check sensitivity.** Redo the analysis with a wider and a sceptical prior. If the decision changes, say so, since the data is not settling the matter.
:::

:::warn "Flat" is not neutral
Beta(1, 1) says a 95% click rate is as plausible as 5%. It also depends on the scale: flat in $p$ is not flat in the log odds. And a prior of exactly zero can never be updated, whatever the evidence.
:::

## Credible intervals

A 95% **credible interval** holds 95% of the posterior probability. Here the sentence everyone wants to say is correct: "given our model and prior, there is a 95% chance that the rate is in this range." The price is the phrase "given our prior".

## A Bayesian A/B decision

Reporting only $P(B > A)$ hides how much you stand to lose. **Expected loss** answers "if I ship B and I am wrong, how much do I give up on average?"

```python bayes_ab.py
import numpy as np
rng = np.random.default_rng(6)
D = 400_000

def compare(kA, nA, kB, nB, a=6, b=114):
    A = rng.beta(a + kA, b + nA - kA, D)
    B = rng.beta(a + kB, b + nB - kB, D)
    lift = B - A
    return (np.mean(B > A), np.percentile(lift, [2.5, 97.5]),
            np.mean(np.maximum(A - B, 0)))              # expected loss if we ship B

for label, args in {"early, 1,000 per arm": (50, 1000, 62, 1000),
                    "later, 10,000 per arm": (500, 10_000, 570, 10_000)}.items():
    pr, (lo, hi), loss = compare(*args)
    print(f"{label:22} P(B > A) = {pr:.3f}   lift {lo*100:+.2f} to {hi*100:+.2f} points   expected loss {loss*100:.3f} points")

# Thompson sampling: three ads, traffic follows the evidence
true = np.array([0.05, 0.045, 0.07]); win = np.full(3, 6.0); lose = np.full(3, 114.0); shown = np.zeros(3, int)
for _ in range(20_000):
    i = np.argmax(rng.beta(win, lose)); y = rng.random() < true[i]
    win[i] += y; lose[i] += 1 - y; shown[i] += 1
print("Thompson sampling, views per ad:", shown, " clicks lost vs always best:", round(float((shown * (0.07 - true)).sum())))
print("Equal split would have lost    :", round(20_000 * float((0.07 - true).mean())))
```

Decision rule: fix a threshold you do not mind losing, such as 0.01 points of conversion, and ship when expected loss falls below it.

**Thompson sampling**, in the last block, draws one plausible rate for each ad from its posterior and shows the ad whose draw is highest. Uncertain ads get tried, and bad ones fade out. It is a **bandit** method: it reduces the cost of learning, but gives less precise estimates of the losing options.

:::note Does Bayesian analysis allow peeking?
The posterior remains a valid summary of belief whenever you look. But if you stop as soon as $P(B>A) > 95\%$, the *rate of false launches* over many experiments still rises above what you would guess. If your organisation cares about that rate, simulate your stopping rule and tune it. Saying "Bayesian tests are immune to peeking" loses marks.
:::

## Hierarchical models: borrowing strength

You have conversion rates for 200 stores, some with 30 visitors and some with 30,000.

| Approach | Assumes | Result |
|---|---|---|
| No pooling | Stores tell you nothing about each other | Small stores look like the best and the worst |
| Complete pooling | All stores are the same | Real differences are lost |
| **Partial pooling** | Store rates come from a common distribution, which you learn | Small stores are pulled toward the average, large ones hardly move |

This is **shrinkage**, and it is the principled answer to ranking stores, sellers or doctors by a rate. It also reduces the false "winners" in multiple comparisons.

## When there is no formula: MCMC

For most models the posterior has no neat form. **MCMC** builds a random walk that visits each parameter value in proportion to its posterior probability. The histogram of visits is the answer. Tools such as PyMC and Stan do this. Check three things: several chains agree ($\hat R$ below about 1.01), the effective sample size is in the hundreds or more, and data simulated from the fitted model resembles the real data (a **posterior predictive check**). A working sampler is on the [Simulation](#monte-carlo) page. **Variational inference** is the faster approximation, and tends to understate uncertainty.

## Bayesian or frequentist?

| | Frequentist | Bayesian |
|---|---|---|
| The unknown parameter is | fixed | described by a distribution |
| Probability is | long-run frequency | degree of belief |
| Output | p-value, confidence interval | posterior, credible interval |
| Outside knowledge | in the design, informally | in the prior, explicitly |
| Strong when | You need guaranteed error rates across many decisions | Data is scarce, history is good, or you need the probability of outcomes |

:::say Say it in the interview: "are you Bayesian or frequentist?"
"I use whichever answers the question. For a large A/B platform with thousands of tests, frequentist methods give error rates we can promise. When data is thin and I have good history, such as ranking new ads or estimating 200 small stores, I use a Bayesian model because pooling helps a great deal. With lots of data and weak priors, the two give nearly the same numbers. The main thing I'd avoid is reading a p-value as if it were a posterior probability."
:::

## Worked by hand

### Bayes with a table and no formulas

A new feature's success rate is unknown. Suppose it could only be 10%, 20% or 30%, and you think each is equally likely. You try it on 5 users, and 2 succeed.

| Rate | Prior | Chance of 2 in 5 | Prior × chance | Posterior |
|---|---|---|---|---|
| 10% | 1/3 | 7.3% | 0.0243 | 12% |
| 20% | 1/3 | 20.5% | 0.0683 | 35% |
| 30% | 1/3 | 30.9% | 0.1029 | 53% |
| **Sum** | 1 | | **0.1955** | 100% |

:::walk
1. List the possible truths and how much you believe each.
2. For each, work out how likely your data would be.
3. Multiply across each row.
4. Divide each product by their sum, so that they add to 100%.
:::

That is the whole method. A smooth prior like the Beta is this table with thousands of rows. "Grid approximation" is exactly this, done by computer.

### Learning day by day

Start with Beta(1, 9): a guess of 10%, held weakly (worth 10 users). Then data arrives.

| Day | Users | Buyers | Posterior | Estimate |
|---|---|---|---|---|
| Start | – | – | Beta(1, 9) | 10.0% |
| 1 | 10 | 3 | Beta(4, 16) | 20.0% |
| 2 | 20 | 2 | Beta(6, 34) | 15.0% |
| 3 | 60 | 9 | Beta(15, 85) | 15.0% |

Yesterday's posterior is today's prior. Processing the days one at a time, or all 90 users at once (14 buyers), gives the same Beta(15, 85). The order does not matter.

### From posterior to a decision

**You will launch if the rate is above 12%. After day 3, how sure are you?**

```text Using the normal shortcut for Beta(15, 85)
Mean 0.15.   sd = sqrt(0.15 x 0.85 / 101) = 0.0355
z = (0.12 - 0.15) / 0.0355 = -0.84      P(rate > 12%) = about 80%
Exact from the Beta: 80%
```

Now a manager can weigh it: an 80% chance of being right, and what does it cost if we are in the other 20%? A p-value cannot give you that sentence.

### Strong and weak priors, side by side

Both people see 3 buyers in 10 users.

```text The same data, two starting beliefs
Weak prior Beta(1, 9)        10 users' worth      ->  (1 + 3)/(10 + 10)       = 20%
Strong prior Beta(100, 900)  1,000 users' worth   ->  (100 + 3)/(1000 + 10)   = 10.2%
The second person has seen a thousand similar cases, and ten new users should hardly move them.
```

## Going deeper

### Deriving the Beta-Binomial update

$$p(\theta \mid k) \propto \underbrace{\theta^k(1-\theta)^{n-k}}_{\text{likelihood}}\cdot\underbrace{\theta^{a-1}(1-\theta)^{b-1}}_{\text{prior}} = \theta^{a+k-1}(1-\theta)^{b+n-k-1}$$

You recognise the shape of a Beta$(a+k,\, b+n-k)$, so the constant must be the Beta's constant. "Recognise the kernel" is the trick behind every conjugate derivation: ignore constants, collect powers, and name the distribution.

### Learning the prior from the data (empirical Bayes)

:::walk
1. Collect past rates from many similar units: 500 ads with at least 1,000 views each.
2. Compute their mean $m$ and variance $v$. Subtract the part of $v$ that is only sampling noise, on average $m(1-m)/n$.
3. Match to a Beta: $a + b = \frac{m(1-m)}{v} - 1$, then $a = m(a+b)$ and $b = (1-m)(a+b)$.
:::

```text Example
Past ads: mean rate 5%, true spread (after removing noise) sd 2%.
a + b = 0.05 x 0.95/0.0004 - 1 = 117.75      a = 5.9,  b = 111.9
This is where the Beta(6, 114) used earlier on this page comes from.
```

### Partial pooling, in code

```python shrink.py
import numpy as np
rng = np.random.default_rng(97)
stores = 200; n = np.round(np.exp(rng.uniform(np.log(30), np.log(30_000), stores))).astype(int)
truth = rng.beta(6, 114, stores); k = rng.binomial(n, truth); raw = k / n

# fit the Beta prior from the observed stores, by maximum likelihood
from scipy.optimize import minimize
from scipy.special import betaln
nll = lambda t: -np.sum(betaln(np.exp(t[0]) + k, np.exp(t[1]) + n - k) - betaln(*np.exp(t)))
a, b = np.exp(minimize(nll, [1.0, 4.0], method="Nelder-Mead").x)
pooled = (a + k) / (a + b + n)

rmse = lambda e: np.sqrt(np.mean((e - truth) ** 2)) * 100
print(f"learned prior: Beta({a:.1f}, {b:.0f})   truth: Beta(6, 114)")
print(f"typical error, in points:  raw rates {rmse(raw):.2f}   one average for all {rmse(k.sum() / n.sum()):.2f}   partial pooling {rmse(pooled):.2f}")
top = lambda e: np.argsort(-e)[:10]
print("visitors in the 'top 10' stores, median:  raw", int(np.median(n[top(raw)])), "  pooled", int(np.median(n[top(pooled)])))
print(f"true rate of the 'top 10', average:       raw {truth[top(raw)].mean():.1%}   pooled {truth[top(pooled)].mean():.1%}   best possible {np.sort(truth)[-10:].mean():.1%}")
```

Partial pooling beats both extremes on error. The raw "top 10" is filled with small stores that were lucky.

### The posterior predictive distribution

To forecast *new data*, average over your uncertainty about the parameter as well as the randomness of the data: $p(\tilde y \mid y) = \int p(\tilde y \mid \theta)\,p(\theta \mid y)\,d\theta$. In practice: draw $\theta$ from the posterior, draw $\tilde y$ given that $\theta$, and repeat.

```text Example: next week's conversions, 1,000 visitors, posterior Beta(8, 132)
Plug in the mean (5.7%):   57 ± 7.3                   only binomial noise
Predictive:                57 ± 20.9                  adds uncertainty about the rate
A stock plan built on the first would run short far more often than expected.
```

### The probability of being best, with three or more options

$P(\text{best})$ for each option is the share of posterior draws in which it wins. It can mislead: with ten nearly equal options, the best may show only 15%. That does not mean the choice matters. Look at **expected loss** instead. When every option's expected loss is tiny, stop testing and pick any.

### Priors you will be asked about

- **Jeffreys**: Beta(½, ½) for a rate. It gives the same answer whatever scale you write the parameter in.
- **Horseshoe / spike-and-slab**: most effects are near zero, a few are large. The Bayesian answer to lasso.
- **Half-normal** for a group-level standard deviation. Avoid "vague" inverse-gamma priors there, which are surprisingly strong near zero.

## Traps

- **Double use of data.** Building the prior from the same data you then analyse.
- **Reporting only the posterior mean.** Its shape is the point.
- **Comparing posteriors by eye.** Compute the difference draw by draw.

## Practice

:::qa [Bayesian|1] Your prior for a coin is Beta(2, 2). You see 7 heads in 10 flips. What is the posterior, its mean, and the chance of heads next?
Beta(9, 5). The mean is $9/14 = 0.643$. The chance of heads on the next flip equals the posterior mean, 0.643. The raw rate, 0.7, has been pulled slightly toward 0.5.
:::

:::qa [Bayesian|2] The sun has risen $n$ days in a row. With a uniform prior on the probability, what is the chance it rises tomorrow?
Laplace's rule of succession: the posterior is Beta$(n+1, 1)$, with mean $\frac{n+1}{n+2}$. More usefully, a service with 30 failure-free days has an estimated daily failure rate of $1/32 \approx 3\%$ under a flat prior, not zero.
:::

:::qa [Bayesian|2] A seller has 5 stars from 3 reviews, and another 4.7 from 400. How do you rank them?
Shrink each toward the site average with a prior worth $m$ reviews: $\frac{m \cdot 4.3 + \sum \text{ratings}}{m + n}$. With $m = 20$: the first gets $(86 + 15)/23 = 4.39$ and the second $(86 + 1880)/420 = 4.68$. Choose $m$ from how much true quality varies between sellers. Ranking by the lower end of an interval is an alternative that penalises uncertainty more.
:::

:::qa [Bayesian|3] Two normal measurements of the same quantity: prior N(10, 4), data mean 14 with variance 1. What is the posterior?
Add precisions (one over variance): $\frac14 + 1 = 1.25$, so the variance is 0.8. Mean: $\frac{0.25 \times 10 + 1 \times 14}{1.25} = 13.2$. The more precise source gets more weight. This is one step of a Kalman filter.
:::

:::qa [Bayesian|3] What is a Bayes factor, and why can it disagree with a p-value?
It is $P(\text{data} \mid H_1)/P(\text{data} \mid H_0)$, averaged over the prior for the effect under $H_1$. With a huge sample and $p = 0.04$, the observed effect is tiny. A vague $H_1$ that expected large effects explains it worse than "exactly zero" does, so the Bayes factor can favour the null. This is Lindley's paradox. It shows that a fixed 5% threshold becomes weak evidence at very large $n$.
:::

:::keys Key takeaways
- Posterior ∝ likelihood × prior. For rates: add successes to $a$ and failures to $b$.
- A prior has a weight in observations. State it and test its influence.
- Decide with expected loss, not only the probability of being better.
- Partial pooling is the right way to compare many small groups.
:::

## References

1. Blitzstein and Hwang. [Introduction to Probability](http://probabilitybook.net). Chapter 8 develops the Beta-Binomial and Gamma-Poisson pairs.
2. PyMC. [Documentation and example gallery](https://www.pymc.io/). Hierarchical models and A/B testing examples in Python.
