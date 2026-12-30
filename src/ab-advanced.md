eb: Applied · 2 of 7
title: A/B testing, the hard parts
lead: What senior interviews ask after you have described a clean experiment. Variance reduction, ratio metrics, users who affect each other, long-term effects, and running hundreds of tests.
meta: Runnable: cuped.py, ratio.py
---
## The question behind this page

"Your users share drivers with each other. Does your A/B test still work?" If you treat riders with a discount, they book more, drivers run out, and the *control* group waits longer. The test compares a helped group with a harmed one, and overstates the benefit. Knowing when the simple design fails is what separates levels.

## CUPED: use the past to remove noise

Much of the variation in a metric comes from users being different from each other *before* the test. **CUPED** (controlled-experiment using pre-experiment data) subtracts the predictable part.

:::walk
1. For each user, take $Y$, the metric during the test, and $X$, the same metric before the test.
2. Compute $\theta = \mathrm{Cov}(X, Y)/\mathrm{Var}(X)$, pooling both arms.
3. Replace $Y$ with $Y - \theta(X - \bar X)$.
4. Run the usual test on the adjusted values.
:::

$$\mathrm{Var}(Y_{\text{adj}}) = \mathrm{Var}(Y)\,(1 - \rho^2)$$

$\rho$ is the correlation between before and after. At $\rho = 0.7$ variance falls by 49%, so you need about half the users. The original paper reported a variance reduction of about 50% on Bing's experiments [[1]].

**Why is it unbiased?** $X$ was fixed before randomisation, so its average is the same in both arms apart from chance. Subtracting it cannot remove any treatment effect. This is also why you must **never** use a covariate measured *after* the test began.

```python cuped.py
import numpy as np
rng = np.random.default_rng(17)

def one_test(n=5000, effect=0.10):
    habit = rng.gamma(2, 1, 2 * n)                       # how active each user is
    x = rng.poisson(3 * habit)                           # orders in the month before
    arm = rng.integers(0, 2, 2 * n)
    y = rng.poisson(1.5 * habit * (1 + effect * 0.35 * arm))
    theta = np.cov(x, y)[0, 1] / x.var(ddof=1)
    y2 = y - theta * (x - x.mean())
    out = []
    for v in (y, y2):
        a, b = v[arm == 0], v[arm == 1]
        se = np.sqrt(a.var(ddof=1)/len(a) + b.var(ddof=1)/len(b)); d = b.mean() - a.mean()
        out += [d, abs(d / se) > 1.96, se]
    return out + [np.corrcoef(x, y)[0, 1]]

r = np.mean([one_test() for _ in range(1500)], axis=0)
null = np.mean([one_test(effect=0) for _ in range(1500)], axis=0)
print(f"correlation before/after        {r[6]:.2f}")
print(f"plain : estimate {r[0]:.4f}  SE {r[2]:.4f}  power {r[1]:.0%}   false alarms {null[1]:.1%}")
print(f"CUPED : estimate {r[3]:.4f}  SE {r[5]:.4f}  power {r[4]:.0%}   false alarms {null[4]:.1%}")
print(f"variance reduction              {1 - (r[5]/r[2])**2:.0%}   (theory: rho squared = {r[6]**2:.0%})")
```

Same estimate, smaller error, more power, and the false alarm rate stays at 5%. Limits: it does nothing for new users, who have no history, and little for metrics that barely persist, such as rare large purchases. Using a machine-learning prediction of $Y$ from many pre-experiment features in place of $X$ extends the idea.

**Related tools:** stratified sampling (balance at assignment), post-stratification (balance at analysis), and capping extreme values, which adds a little bias to remove a lot of variance.

## Ratio metrics: the unit mismatch

You randomise users, but the metric is clicks per view. Views from one user are correlated, so treating each view as independent understates the error.

The delta method gives the correct variance for $R = \bar Y/\bar X$, where $Y$ is clicks per user and $X$ is views per user:

$$\mathrm{Var}(R) \approx \frac{1}{n\bar X^2}\left(s_Y^2 - 2R\,s_{XY} + R^2 s_X^2\right)$$

```python ratio.py
import numpy as np
rng = np.random.default_rng(23)

def arm(n):
    ctr = rng.beta(2, 18, n); views = rng.geometric(0.05, n)       # each user has their own click rate
    return rng.binomial(views, ctr), views

def naive(y, x):
    p = y.sum() / x.sum(); return p, p * (1 - p) / x.sum()
def delta(y, x):
    n, R = len(y), y.sum() / x.sum(); c = np.cov(y, x)
    return R, (c[0, 0] - 2 * R * c[0, 1] + R * R * c[1, 1]) / (n * x.mean() ** 2)

hits = {"naive, views as rows": 0, "delta method, users": 0}
reps = 3000
for _ in range(reps):                                             # A/A tests: no true difference
    A, B = arm(1000), arm(1000)
    for name, f in zip(hits, (naive, delta)):
        (pa, va), (pb, vb) = f(*A), f(*B)
        hits[name] += abs(pb - pa) / np.sqrt(va + vb) > 1.96
for k, v in hits.items(): print(f"{k:24} false alarm rate {v / reps:.1%}")
```

The naive analysis raises the false alarm rate from 5% to over 20%. This is the most common serious mistake in home-made experiment analysis. A user-level bootstrap is the slow alternative that needs no formula. Deng, Knoblich and Lu's guide covers this and percentile metrics [[2]].

## Interference: when users affect each other

The standard analysis assumes that one user's treatment does not change another's outcome. The formal name is **SUTVA**, the stable unit treatment value assumption.

:::flow Where interference comes from, and the design that handles it.
n a r 15 15 215 58 | Shared supply | drivers, stock, ad budgets | Treated riders use up drivers, making control look worse. The test overstates the gain.
n b r 15 90 215 58 | Social network | messages, invites | Treated users influence friends in control. The test understates the gain.
n c r 15 165 215 58 | Two-sided market | prices, ranking | A seller ranked higher for treated buyers changes stock for control buyers.
n d t 290 15 215 58 | Switchback | region x time slots | The whole region flips between versions over time slots.
n e t 290 90 215 58 | Cluster randomisation | groups of friends | Randomise communities so most connections stay inside one arm.
n f t 290 165 215 58 | Geo test | whole cities | Few units, so match cities and compare with synthetic control.
n g a 560 15 185 58 | Cost | carry-over, few units | Effects leak between slots. Leave gaps, and analyse by slot.
n h a 560 90 185 58 | Cost | far fewer units | Correlated outcomes inside clusters reduce the effective sample.
n i a 560 165 185 58 | Cost | low power | Often only dozens of cities, with large differences between them.
e a d
e b e
e c f
e d g
e e h
e f i
:::

A **switchback** test alternates treatment and control within a region across time slots. DoorDash described using this for delivery pricing, because orders in one area draw on the same couriers [[3]]. Analyse it with the region-time slot as the unit, not the delivery. In a later post the team also pointed out what switchbacks cannot do: measure slow learning, since no courier gets a consistent experience [[4]].

```text Example: how clustering shrinks your sample
Design effect = 1 + (m - 1) x ICC
m = average cluster size, ICC = share of variance that lies between clusters

2,000 slots with 50 deliveries each = 100,000 deliveries. ICC = 0.10
Design effect = 1 + 49 x 0.10 = 5.9
Effective sample = 100,000 / 5.9 = about 17,000
```

## Long-term effects

A two-week test can point the wrong way. Showing more ads raises revenue now and drives users away later.

- **Holdback**: keep 1 to 5% of users on the old version for months.
- **Proxy metrics**: find short-term signals that predict the long-term outcome, using past experiments, not only correlations between users.
- **Cumulative holdout**: a group that receives none of a quarter's launches. It usually shows a smaller gain than the sum of individual tests, because of the winner's curse and overlap between features.

## Running many experiments

- **Overlapping tests** are normal: with independent random assignment, other tests add noise equally to both arms. Keep tests apart only if they could combine badly, such as two changes to the same button.
- **Interaction**: to know whether A and B work together, use a 2 by 2 factorial design. It estimates both main effects with the full sample. Detecting an interaction of the same size takes about four times the users.
- **Bandits or A/B?** Use a bandit when the aim is to earn during the test, feedback is quick, and options are short-lived, like headlines. Use A/B when you need an unbiased effect size, watch several metrics, or outcomes arrive late.

:::say Say it in the interview: "how would you test a new surge pricing algorithm?"
"Not with a user-level split, because riders share drivers and prices change supply for everyone. I'd use a switchback: randomise city by 30-minute or hour slots between algorithms, with a short buffer at each change so leftover effects do not mix. The unit of analysis is the city-slot, and I'd use the same slot in the previous week as a covariate to cut noise. Primary metric: completed trips or contribution per slot. Guardrails: wait time and driver earnings. Slot length is a trade-off: longer slots reduce carry-over but give fewer units. I'd use historical data to simulate and choose. It won't show whether drivers change their habits, so I'd follow with a longer city-level rollout."
:::

## Worked by hand

### CUPED on six users

Before the test, users already differed. $X$ is last month's orders, and $Y$ is orders during the test.

| User | Group | X (before) | Y (during) |
|---|---|---|---|
| 1 | Control | 2 | 3 |
| 2 | Control | 6 | 6 |
| 3 | Control | 10 | 11 |
| 4 | Treatment | 1 | 3 |
| 5 | Treatment | 5 | 7 |
| 6 | Treatment | 9 | 10 |

```text Step by step
Plain averages of Y      control 6.67,  treatment 6.67        difference 0.00
But treatment users started lower:  X averages 6 against 5
θ (slope of Y on X)      about 0.92
Adjusted Y               Y - 0.92 x (X - 5.5)
   control average       6.67 - 0.92 x (6 - 5.5) = 6.21
   treatment average     6.67 - 0.92 x (5 - 5.5) = 7.13
Adjusted difference      +0.92 orders
```

The plain comparison hid the gain, because treatment happened to get quieter users. CUPED asks a fairer question: did each group do better *than its own past suggests*? With thousands of users the averages of $X$ would be almost equal, and the main benefit is less noise.

### Why rows are not people: a tiny example

Click rate, with views as rows. Two users per group.

```text Same totals, very different certainty
Group A:  user 1 clicked 50 of 100 views.   user 2 clicked 0 of 100 views.     Total 50/200 = 25%
Treating 200 views as independent:   sqrt(0.25 x 0.75/200)  = 3 points of error
In truth you met TWO people: one loves it, one ignores it. The next person could be either.
Spread between users: 50% and 0%, so the standard error is 25 points.
```

Ask "if I repeated this, what would be drawn again?" The answer is users, so users are the unit.

### Interference in a story

100 riders and 10 drivers. You give a discount to 50 riders.

| | Before | With the test |
|---|---|---|
| Treated riders get a ride | 5 of 50 | 7 of 50 |
| Control riders get a ride | 5 of 50 | 3 of 50 |
| **All rides** | **10** | **10** |

The test reports 14% against 6%: "the discount more than doubles rides!" In truth, no extra ride happened. Treated riders took them from control riders, because there are only 10 drivers. A switchback test, with the whole city on or off, would show 10 against 10.

### The winner's curse with dice

Ten teams test ten ideas. All are worthless, and each result is pure luck, like rolling a die. The best team rolled a 6. If you launch that idea and roll again, you expect 3.5, not 6. The idea did not get worse. It was picked *because* it was lucky. Always expect a winner to shrink, and re-test the big ones.

## Going deeper

### Why the CUPED formula is optimal

Take $Y_{adj} = Y - \theta(X - E[X])$. Its variance is $\sigma_Y^2 - 2\theta\sigma_{XY} + \theta^2\sigma_X^2$, a parabola in $\theta$. The minimum is at $\theta = \sigma_{XY}/\sigma_X^2$, the regression slope, and the value there is $\sigma_Y^2(1-\rho^2)$. Any other $\theta$ remains unbiased, only less efficient. So using a slightly wrong $\theta$ is safe.

**CUPED, regression adjustment and difference in differences** are one family. Setting $\theta = 1$ gives the difference between after and before. When $\rho < 0.5$ (with equal variances) that choice makes the variance *larger* than doing nothing. CUPED can never do worse than nothing in large samples.

### Deriving the ratio variance

Write $R = \bar Y/\bar X$ and expand around the means: $\hat R - R \approx \frac{1}{\mu_X}(\bar Y - R\bar X)$. So the ratio behaves like the average of the per-user value $W_i = Y_i - RX_i$, divided by $\mu_X$. This is **linearisation**. In practice, compute $W_i$ for each user with $R$ from control, and you can run ordinary t-tests and CUPED on it.

### Choosing a switchback slot length

:::walk
1. **Carry-over** time: how long after a switch does the old regime still affect outcomes? For deliveries, about the length of one delivery.
2. Discard a **burn-in** period after each switch of at least that long.
3. Longer slots waste less on burn-in, but give fewer units.
4. **Simulate on history.** Assign fake switches to past data, measure the variance of the estimate for each slot length, and add the bias expected from carry-over.
:::

```text Example: the trade-off
30 minutes lost after each switch, 14 days, 20 zones
Slot length     Slots in total     Usable share     Weakness
1 hour             6,720              50%           half the data discarded
2 hours            3,360              75%           a common compromise
4 hours            1,680              88%           few units per time of day
Balance by hour of day and day of week, so dinner time is not mostly treatment.
```

### Few clusters: why the t-test on cities fails

With 10 cities per arm, clustered standard errors are biased downwards, and false alarms can reach 10% or more. Use a t-distribution with (clusters − 2) degrees of freedom on city-level averages, a **wild cluster bootstrap**, or **randomisation inference**: reassign treatment among the cities in all allowed ways and see how extreme your result is.

```python randinf.py
import numpy as np
from itertools import combinations
rng = np.random.default_rng(109)
base = rng.normal(100, 15, 12)                                     # 12 cities, last year's level
y = base + rng.normal(4, 3, 12); treated = np.array([0, 3, 4, 7, 8, 11]); y[treated] += 6
growth = y - base
stat = lambda idx, v: v[list(idx)].mean() - np.delete(v, list(idx)).mean()
for name, v in (("raw level", y), ("change from last year", growth)):
    obs = stat(treated, v); null = [stat(c, v) for c in combinations(range(12), 6)]
    print(f"{name:22} effect {obs:5.1f}   p = {np.mean(np.abs(null) >= abs(obs) - 1e-9):.3f}   ({len(null)} possible assignments)")
```

With only 12 cities, subtracting last year's level turns a hopeless comparison into a clear one. In geo tests, a good baseline matters more than anything else. Note the floor: with 6 against 6 there are 924 assignments, so the smallest two-sided p-value is 2/924 = 0.002. With 3 against 3 it is 0.1, so significance is impossible.

### Estimating interference itself

Randomise at **two levels**: some clusters get 80% treated, others 20%. Then compare *untreated* users in the two kinds of cluster. Any difference is spillover. The effect that matters for a launch is "everyone treated against nobody treated" (the global treatment effect), and it includes the spillover.

### Correcting for the winner's curse

If the true effects of your past experiments have mean 0 and standard deviation $\tau$, the best estimate of a new one is $\hat\delta \cdot \frac{\tau^2}{\tau^2 + SE^2}$.

```text Example: what to put in the forecast
Past launches: true effects have sd τ = 0.5%.   New test: +1.5% with SE 0.6%  (z = 2.5, p = 0.012)
Shrinkage factor = 0.25/(0.25 + 0.36) = 0.41
Honest forecast  = 0.41 x 1.5% = +0.6%
Add up quarterly impact with the shrunk numbers, and the finance team will start to believe you.
```

## Practice

:::qa [A/B advanced|2] Can you use CUPED with a covariate other than the same metric?
Yes, anything measured before exposure: country, device, tenure, a model's prediction. The same metric in the pre-period usually has the highest correlation. Several covariates at once is equivalent to a regression of $Y$ on treatment and pre-treatment covariates. Never use anything the treatment could have changed.
:::

:::qa [A/B advanced|2] You have 5 variants against one control. How do you split traffic, and how do you handle multiplicity?
All comparisons share the control, so it deserves more traffic. The optimal ratio is $\sqrt{k} : 1$, so with 5 variants give control about 2.2 times each variant's share. For multiplicity, Dunnett's test is designed for many-to-one comparisons and is less strict than Bonferroni. Confirm the winner in a follow-up, because the best of five is inflated.
:::

:::qa [A/B advanced|3] Only 30% of users in the treatment group actually used the feature. How do you measure its effect on users?
Comparing users with non-users is biased, since they chose to use it. Report the **intention-to-treat** effect: everyone assigned, against everyone in control. For the effect on those who used it because they were offered it (the complier average effect), divide by the uptake difference: ITT / 0.30, if nobody in control has access. This is an instrumental variable estimate, with assignment as the instrument. It assumes that being offered the feature has no effect other than through using it.
:::

:::qa [A/B advanced|3] Treatment has the same average as control, but you suspect it helps some and hurts others. How do you investigate?
First, compare variances and quantiles between arms: if effects differ between people, the spread usually changes. Then test a few pre-planned segments with interaction terms. For exploration use causal forests or an uplift model with sample splitting, so the data that finds a segment is not the data that estimates its effect. Validate by targeting: run a new test in which the predicted winners receive the treatment.
:::

:::qa [A/B advanced|3] How do you test a new recommendation model with much less traffic than an A/B test needs?
Use **interleaving**: mix results from both rankers in one list for each user and count which ranker's items get the clicks. Every user compares both, so between-user noise disappears, and far fewer users are needed. It tells you which ranker users prefer, but not the effect on revenue or retention. So use it as a filter, then A/B test the winner. Offline evaluation on logged data with inverse propensity weighting is another filter, but it needs randomness in the logging policy.
:::

:::keys Key takeaways
- CUPED removes a share $\rho^2$ of the variance, using only pre-test data.
- Randomise by user, analyse by user, or use the delta method for ratios.
- Shared supply or social links break user-level tests: use switchback, clusters or geography.
- ICC and cluster size decide your true sample size.
:::

## References

1. Deng, Xu, Kohavi and Walker. [Improving the sensitivity of online controlled experiments by utilizing pre-experiment data](https://exp-platform.com/cuped/). WSDM 2013. Introduces CUPED and reports results from Bing.
2. Deng, Knoblich and Lu. [Applying the delta method in metric analytics](https://arxiv.org/abs/1803.06336). KDD 2018.
3. Kastelman and Ramesh, DoorDash. [Switchback tests and randomized experimentation under network effects](https://careersatdoordash.com/?p=78). February 2018.
4. Feng and Bauman, DoorDash. [Balancing network effects, learning effects, and power in experiments](https://careersatdoordash.com/?p=6696). February 2022.
