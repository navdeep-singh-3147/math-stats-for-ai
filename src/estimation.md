eb: Statistics · 2 of 11
title: Estimation and likelihood
lead: How to turn data into a best guess for an unknown quantity, how to say which guess is better, and why maximum likelihood is the idea under almost every model you train, from logistic regression to language models.
meta: Runnable: mle.py
---
## The question behind this page

"Why do we minimise cross-entropy when we train a classifier?" Many ML candidates say "it works well". The full answer is one sentence: it is maximum likelihood for a categorical outcome. This page builds up to that sentence.

## Estimators, and what makes one good

A **parameter** is the unknown truth, such as the real conversion rate $p$. An **estimator** is a rule that turns data into a guess, such as "buyers divided by visitors". The guess itself is an **estimate**.

| Property | Plain meaning | Example |
|---|---|---|
| Unbiased | Right on average over many samples | $\bar X$ for the mean |
| Low variance | Changes little between samples | $\bar X$ has variance $\sigma^2/n$ |
| Consistent | Gets to the truth as data grows | Nearly every estimator you use |
| Efficient | Smallest possible variance among unbiased ones | $\bar X$ for normal data |
| Robust | Survives a few bad values | Median |

The error you care about combines the first two: $\text{MSE} = \text{bias}^2 + \text{variance}$. A slightly biased estimator with much lower variance can win. This is the logic of ridge regression, shrinkage and Bayesian priors.

### Why divide by n − 1?

This is asked constantly. The sample variance uses $n-1$:

$$s^2 = \frac{1}{n-1}\sum (x_i - \bar x)^2$$

:::walk
1. We want the average squared distance from the **true** mean $\mu$, but we do not know it, so we use the sample mean $\bar x$.
2. $\bar x$ is by construction the point *closest* to our data. So distances from it are too small.
3. How much too small? $E\left[\sum (x_i - \bar x)^2\right] = (n-1)\sigma^2$, not $n\sigma^2$.
4. Dividing by $n-1$ corrects exactly for that. We say one **degree of freedom** was used up estimating the mean.
:::

```text Example: see the shortfall with two values
True distribution: a fair coin scored 0 or 1.   True variance = 0.25
Samples of size 2, equally likely:
  (0,0): sum of squares about its mean = 0
  (0,1): (0-½)² + (1-½)² = 0.5
  (1,0): 0.5
  (1,1): 0
Average sum of squares = 0.25
Divide by n = 2      -> 0.125    half the truth
Divide by n - 1 = 1  -> 0.25     correct
```

A subtlety that impresses: $s^2$ is unbiased for the variance, but $s$ is still slightly too low for the standard deviation, because the square root is a curve (Jensen's inequality). For large $n$ none of this matters.

## Maximum likelihood

The **likelihood** is the probability of the data you saw, viewed as a function of the parameter. **Maximum likelihood estimation** (MLE) picks the parameter that makes your data least surprising.

:::flow The recipe for any maximum likelihood question.
n a b 15 20 165 64 | 1 Write the model | probability of one point | State the distribution of one observation, given the parameter.
n b b 200 20 165 64 | 2 Multiply | independent points | The likelihood is the product over all data points.
n c a 385 20 165 64 | 3 Take the log | products become sums | The logarithm has its peak in the same place and avoids tiny numbers.
n d t 570 20 165 64 | 4 Maximise | derivative = 0 | Solve by hand if possible, otherwise by gradient steps. Check the boundary if the range depends on the parameter.
e a b
e b c
e c d
:::

```text Example: MLE of a conversion rate
Data: k buyers among n visitors.
Likelihood       L(p)  = p^k (1-p)^(n-k)
Log-likelihood   l(p)  = k ln p + (n-k) ln(1-p)
Derivative       k/p - (n-k)/(1-p) = 0
Solve            k(1-p) = (n-k)p   ->   p = k/n
```

The same recipe gives $\hat\lambda = \bar x$ for Poisson, $\hat\lambda = 1/\bar x$ for exponential, and for a normal $\hat\mu = \bar x$, $\hat\sigma^2 = \frac1n\sum(x_i - \bar x)^2$. That last one divides by $n$, so the MLE is biased. MLE does not promise to be unbiased.

### When calculus fails: the uniform

```text Example: data uniform on 0 to θ. Observed 3, 7, 5. What is θ?
Likelihood = (1/θ)^3 if θ >= 7, and 0 otherwise.
It falls as θ grows, so take the smallest allowed value: θ = max = 7.
The derivative is never zero. The answer sits on the boundary.

This is biased low: E[max] = n/(n+1) θ. Correct it: (n+1)/n x max = 4/3 x 7 = 9.33
```

The discrete version is the **German tank problem**: from serial numbers, with maximum $m$ among $k$ sampled, the best unbiased estimate of the total is $m + m/k - 1$. With a maximum of 60 from 4 tanks, that gives 74.

### Loss functions are likelihoods

| Assume the outcome is | Maximising likelihood means minimising | Model |
|---|---|---|
| Normal with constant variance | squared error | linear regression |
| Laplace (heavier tails) | absolute error, giving the median | robust regression |
| Bernoulli | binary cross-entropy | logistic regression |
| Categorical | cross-entropy | softmax classifiers, language models |
| Poisson | Poisson deviance | count models |

A language model is trained to maximise the probability of the next token in its corpus. Its loss is the average negative log-likelihood, and **perplexity** is $e^{\text{loss}}$.

```python mle.py
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(2)

# Session lengths in minutes, gamma distributed. No closed form for the shape.
x = rng.gamma(shape=2.5, scale=4.0, size=800)

from scipy.special import gammaln
def nll(t):
    k, s = np.exp(t)                                    # exp keeps both positive
    return -np.sum((k - 1) * np.log(x) - x / s - gammaln(k) - k * np.log(s))

fit = minimize(nll, x0=[0.0, 0.0])
k, s = np.exp(fit.x)
from statsmodels.tools.numdiff import approx_hess
cov = np.linalg.inv(approx_hess(fit.x, nll))            # inverse of the observed Fisher information
se = np.sqrt(np.diag(cov)) * np.exp(fit.x)     # delta method: back to the original scale
print(f"shape {k:.2f} +/- {1.96*se[0]:.2f}   scale {s:.2f} +/- {1.96*se[1]:.2f}   (truth 2.50, 4.00)")

# Why divide by n-1: average of both versions over many samples of size 5, true variance 9
v = np.var(rng.normal(0, 3, (200_000, 5)), axis=1)
print(f"divide by n: {v.mean():.2f}    divide by n-1: {(v * 5 / 4).mean():.2f}    truth 9")
```

## How precise is the MLE? Fisher information

**Fisher information** measures how sharply the log-likelihood peaks. A sharp peak means the data pins the parameter down.

$$I(\theta) = -E\left[\frac{\partial^2 \ell}{\partial \theta^2}\right] \qquad \hat\theta \approx N\!\left(\theta,\ \frac{1}{I(\theta)}\right)$$

- For large samples, the MLE is approximately normal, centred on the truth, with this variance.
- **Cramér-Rao bound:** no unbiased estimator can have variance below $1/I(\theta)$. The MLE reaches it as $n$ grows, which is the formal reason it is the default.
- For a Bernoulli, $I = \frac{n}{p(1-p)}$, so the variance is $p(1-p)/n$, the formula you already know.
- **Invariance:** the MLE of $g(\theta)$ is $g(\hat\theta)$. The MLE of the odds is $\hat p/(1-\hat p)$.

## Adding a prior: MAP

**Maximum a posteriori** (MAP) estimation maximises likelihood times prior. In logs, the prior becomes a penalty:

$$\hat\theta_{MAP} = \arg\max\ \big[\ell(\theta) + \log p(\theta)\big]$$

A normal prior centred on zero gives $-\lambda\theta^2$, which is **ridge** (L2). A Laplace prior gives $-\lambda|\theta|$, which is **lasso** (L1). So regularisation is a prior belief that coefficients are small. With lots of data the likelihood dominates, and MAP and MLE agree.

```text Example: three visitors, none converted
MLE:                          0/3 = 0%        absurd as a forecast
MAP with prior Beta(2, 20):   (0+2-1) / (3+2+20-2) = 1/23 = 4.3%
Laplace smoothing:            (0+1) / (3+2) = 20%      a uniform prior, far too strong here
```

## Other ideas worth one sentence each

- **Method of moments:** set the sample mean and variance equal to their formulas and solve. Quick, less efficient, and a good starting point for MLE.
- **Sufficient statistic:** a summary that keeps all the information about the parameter. For conversions, $(k, n)$ is enough, and the order of visits adds nothing.
- **EM algorithm:** MLE with hidden variables. Guess the hidden labels (E step), fit as if they were known (M step), repeat. It fits Gaussian mixtures. It can stop at a local peak, so use several starts.
- **James-Stein shrinkage:** when estimating three or more means at once, pulling them all toward a common value beats estimating each separately, in total squared error.

:::say Say it in the interview: "likelihood versus probability"
"Same formula, different thing held fixed. With probability, the parameter is fixed and I ask how likely various data are: a fair coin gives 7 heads in 10 flips 12% of the time. With likelihood, the data is fixed at 7 heads, and I ask how well different parameters explain it. p = 0.7 explains it best, so that is the maximum likelihood estimate. A likelihood is not a probability distribution over the parameter. To get one I need a prior and Bayes' rule."
:::

## Worked by hand

### See a likelihood with your own eyes

You flip a coin 10 times and get 7 heads. Try some values of $p$ and ask how well each explains the data. The likelihood is $\binom{10}{7}p^7(1-p)^3$.

| If $p$ were | Chance of exactly 7 heads |
|---|---|
| 0.3 | 0.9% |
| 0.5 | 11.7% |
| 0.6 | 21.5% |
| **0.7** | **26.7%** |
| 0.8 | 20.1% |
| 0.9 | 5.7% |

The largest is at 0.7, which is 7/10. That is maximum likelihood: try every possible truth, and keep the one under which your data is least surprising. Calculus only saves you from trying them all.

Notice that 0.6 and 0.8 are nearly as good. With 10 flips you cannot rule them out. With 700 heads in 1,000, the likelihood at 0.6 would be practically zero. A narrower peak means more certainty.

### Full derivation for a Poisson rate

Tickets per hour over 5 hours: 3, 5, 2, 6, 4. What is the rate $\lambda$?

:::walk
1. **Probability of one hour**: $e^{-\lambda}\lambda^{x}/x!$.
2. **Multiply the five**: $e^{-5\lambda}\,\lambda^{3+5+2+6+4}$, times a constant with no $\lambda$ in it.
3. **Take the log**: $-5\lambda + 20\ln\lambda$ + constant.
4. **Derivative equals zero**: $-5 + 20/\lambda = 0$.
5. **Solve**: $\lambda = 20/5 = 4$, the ordinary average.
6. **Standard error**: $\sqrt{\lambda/n} = \sqrt{4/5} = 0.89$. So roughly 2.2 to 5.8 tickets an hour. Five hours is not much data.
:::

### Bias and variance with numbers

Three people estimate a true value of 100, many times each.

| | Average guess | Spread (sd) | Bias² | Variance | MSE |
|---|---|---|---|---|---|
| Anil | 100 | 10 | 0 | 100 | **100** |
| Bina | 104 | 3 | 16 | 9 | **25** |
| Chetan | 110 | 1 | 100 | 1 | **101** |

Anil is right on average and rarely close. Chetan is very consistent and always wrong. Bina is a little off and nearly always near. If you can have only one guess, ask Bina. This is why a slightly biased model, such as ridge regression, often predicts better.

### MAP: adding what you already knew

Same coin, 7 heads in 10. But coins are usually fair, so start with a prior worth 20 imaginary flips, 10 of each.

```text Combine real and imaginary flips
Data only (MLE)             7 / 10                    = 0.70
With the prior, on average  (7 + 10) / (10 + 20)      = 0.57
After 700 heads in 1,000    (700 + 10) / (1000 + 20)  = 0.696
The prior matters when data is scarce, and fades when it is plentiful.
```

## Going deeper

### The proof that n − 1 is exact

$$\sum (x_i - \bar x)^2 = \sum (x_i - \mu)^2 - n(\bar x - \mu)^2$$

Take expectations: $n\sigma^2 - n \cdot \frac{\sigma^2}{n} = (n-1)\sigma^2$. The lost $\sigma^2$ is precisely the variance of the sample mean. The same accounting in a regression with $k$ coefficients gives the divisor $n - k$.

A twist to mention: dividing by $n+1$ gives the smallest **mean squared error** for normal data. "Unbiased" and "best" are different goals.

### Why the MLE is approximately normal

:::walk
1. The slope of the log-likelihood (the **score**) is zero at $\hat\theta$, and has mean zero at the true $\theta$.
2. Expand the score in a straight line around the truth: $0 \approx \ell'(\theta) + (\hat\theta - \theta)\,\ell''(\theta)$.
3. So $\hat\theta - \theta \approx \ell'(\theta)/(-\ell''(\theta))$.
4. The top is a sum of $n$ independent terms: normal, with variance $I(\theta)$. The bottom settles at $I(\theta)$.
5. The ratio is normal with variance $I/I^2 = 1/I$.
:::

### Three tests from one likelihood

| Test | Measures | Needs |
|---|---|---|
| Wald | Horizontal distance: $(\hat\theta-\theta_0)/SE$ | The fitted full model |
| Likelihood ratio | Vertical drop: $2(\ell(\hat\theta)-\ell(\theta_0)) \sim \chi^2$ | Both models |
| Score | Slope at $\theta_0$ | Only the null model |

They agree in large samples. In small ones, the likelihood ratio is usually the most reliable, because it does not depend on how you write the parameter. The Wald test on $p$ and on $\log$ odds can disagree. The Wilson interval for a proportion is the score test turned inside out.

```text Example: 2 successes in 20, test p = 0.3
Wald     (0.10 - 0.30)/sqrt(0.1 x 0.9/20)  = -2.98      p = 0.003
Score    (0.10 - 0.30)/sqrt(0.3 x 0.7/20)  = -1.95      p = 0.051
LR       2[2 ln(0.1/0.3) + 18 ln(0.9/0.7)] = 4.65       p = 0.031
Exact binomial, two-sided                                p = 0.053
The Wald test uses the noise at the estimate, not at the null, and is far too confident.
```

### When your model is wrong

MLE then converges to the parameter whose distribution is closest to the truth in KL divergence: the best wrong answer. The estimate can still be useful, but the usual standard error is not valid, because the two versions of Fisher information no longer agree. The **sandwich** estimator, $A^{-1}BA^{-1}$, uses the curvature ($A$) and the actual variability of the score ($B$). Robust regression standard errors are this formula.

### EM by hand

```text Example: two coins, unknown biases, and you were not told which coin was used
Five sets of 10 flips. Heads: 5, 9, 8, 4, 7.   Start: A = 0.6, B = 0.5

E step: how likely is each set to come from A?   ratio of 0.6^h 0.4^(10-h) to 0.5^10
   5 heads: 0.45    9 heads: 0.80    8 heads: 0.73    4 heads: 0.35    7 heads: 0.65
M step: weighted share of heads
   A = (0.45x5 + 0.80x9 + 0.73x8 + 0.35x4 + 0.65x7) / (10 x 2.98) = 21.3/29.8 = 0.71
   B = (0.55x5 + 0.20x9 + 0.27x8 + 0.65x4 + 0.35x7) / (10 x 2.02) = 11.7/20.2 = 0.58
Repeat. It settles near A = 0.80, B = 0.52.
```

Each round is guaranteed not to lower the likelihood. K-means is the version in which every point is assigned fully to one cluster.

### AIC and BIC

Adding parameters always raises the likelihood, so penalise: $AIC = 2k - 2\ell$ and $BIC = k\ln n - 2\ell$. AIC estimates out-of-sample prediction error and favours slightly larger models. BIC approximates the Bayesian evidence and picks the true model when it is among the candidates and $n$ is large. For $n > 7$, BIC penalises more.

## Traps

- **"Unbiased is always better."** Compare MSE.
- **Trusting an MLE from tiny samples.** Its guarantees are for large $n$.
- **Perfectly separated classes.** In logistic regression the likelihood keeps rising as coefficients go to infinity, so no MLE exists. Add a penalty.
- **Confusing the variance of data with the variance of the estimate.**

## Practice

:::qa [Estimation|1] Derive the MLE for the rate of an exponential distribution.
$\ell(\lambda) = n\ln\lambda - \lambda\sum x_i$. The derivative $n/\lambda - \sum x_i = 0$ gives $\hat\lambda = n/\sum x_i = 1/\bar x$. The second derivative, $-n/\lambda^2$, is negative, so it is a maximum. That also gives the standard error $\hat\lambda/\sqrt n$.
:::

:::qa [Estimation|2] What if some session times are censored, so you only know they lasted at least 30 minutes?
A finished session contributes its density $\lambda e^{-\lambda x}$. A censored one contributes the chance of lasting that long, $e^{-\lambda c}$. The MLE becomes $\hat\lambda = \text{number finished} / \text{total observed time}$. Dropping censored sessions overstates the rate, and treating them as ending at 30 does too.
:::

:::qa [Estimation|2] Why do we use the log-likelihood instead of the likelihood?
Three reasons. The product of many small probabilities underflows in floating point. Sums are easier to differentiate, and they allow gradients on mini-batches. And the log is increasing, so the peak does not move.
:::

:::qa [Estimation|2] You have two unbiased estimates of the same quantity, with variances 1 and 4. How do you combine them?
Weight by inverse variance: $w_1 = \frac{1/1}{1/1 + 1/4} = 0.8$ and $w_2 = 0.2$. The combined variance is $1/(1 + 1/4) = 0.8$, better than either alone. A simple average would give $(1+4)/4 = 1.25$, worse than using only the first. This rule is behind meta-analysis and the Kalman filter.
:::

:::qa [Estimation|3] Why is minimising cross-entropy the same as minimising KL divergence?
$H(p, q) = H(p) + KL(p \,\|\, q)$. The data distribution $p$ does not depend on the model, so $H(p)$ is a constant. Minimising cross-entropy therefore minimises the KL divergence from data to model, and it is also the negative average log-likelihood. The best achievable loss is $H(p)$, not zero.
:::

:::keys Key takeaways
- MSE = bias² + variance. A little bias can be a good trade.
- MLE: write, multiply, log, maximise. Check the boundary.
- Common losses are negative log-likelihoods, and penalties are log priors.
- Precision comes from Fisher information, the curvature at the peak.
:::

## References

1. Blitzstein and Hwang. [Introduction to Probability](http://probabilitybook.net). For the distributions used here. Likelihood theory is standard material in any mathematical statistics text, such as Casella and Berger, *Statistical Inference*, Chapters 6 and 7.
