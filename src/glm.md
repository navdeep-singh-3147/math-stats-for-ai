eb: Statistics · 10 of 11
title: Models for counts and rates
lead: When the outcome is a count, a rate, a category or full of zeros, ordinary regression gives nonsense such as minus two orders. This page covers the family of models built for these outcomes, how to read them, and how to choose.
meta: Runnable: poisson_reg.py, hurdle.py
---
## The question behind this page

You predict support tickets for each customer with linear regression. It forecasts −1.3 tickets for a small customer. And its error bars are the same for a customer with 2 tickets and one with 2,000. Counts do not behave like that. You need a model that knows it is counting.

## One idea behind the whole family

A **generalised linear model** (GLM) has three parts:

1. **A straight-line score**, as in ordinary regression: $\eta = \beta_0 + \beta_1x_1 + \dots$
2. **A link** that turns the score into a sensible average, for example always positive.
3. **A distribution** that says how real values scatter around that average.

:::flow Choose the model from the kind of outcome. Click a box.
n q bx 15 150 120 60 | Outcome | what is it? | Look at what values are possible, before thinking about models.
n a b 190 5 150 50 | Any number | profit, change | Can be negative, roughly symmetric.
n b b 190 70 150 50 | Yes or no | churned? | Only 0 and 1.
n c a 190 135 150 50 | A count | 0, 1, 2 ... | Tickets, orders, visits.
n d a 190 200 150 50 | A positive amount | cost, time | Never negative, long right tail.
n e r 190 265 150 50 | A category | 3 or more | Plan chosen, star rating.
n f t 430 5 250 50 | Linear regression | straight link | The average itself is a straight line.
n g t 430 70 250 50 | Logistic regression | log-odds link | The log of the odds is a straight line.
n h t 430 135 250 50 | Poisson, negative binomial | log link | The log of the average is a straight line, so effects are percentages.
n i t 430 200 250 50 | Gamma, or log of y | log link | The spread grows with the average.
n j t 430 265 250 50 | Multinomial, ordinal | softmax, cut-offs | Ordinal if the categories have an order, such as star ratings.
e q a
e q b
e q c
e q d
e q e
e a f
e b g
e c h
e d i
e e j
:::

## Poisson regression

$$\ln(\text{average count}) = \beta_0 + \beta_1 x$$

Because of the log, effects **multiply**. A coefficient of 0.2 means that the count is multiplied by $e^{0.2} = 1.22$: 22% more for each unit.

```text Example: reading a fitted model
ln(tickets per month) = 0.5 + 0.2 x seats(tens) - 0.4 x has_onboarding

A customer with 20 seats, no onboarding     e^(0.5 + 0.4)        = e^0.9 = 2.46 tickets
The same customer, with onboarding          e^(0.9 - 0.4)        = e^0.5 = 1.65 tickets
Effect of onboarding                        e^(-0.4) = 0.67      = 33% fewer tickets
It is 33% fewer for everyone, but it saves more tickets for a large customer.
```

### Offsets: counts over different periods

One customer was watched for 12 months, and another for 2. You cannot compare 12 tickets with 3 directly. Add $\ln(\text{months})$ to the score, with its coefficient fixed at 1. This is an **offset**. It turns a model of counts into a model of *rates*.

```text Example
Customer A: 12 tickets in 12 months  = 1.0 per month
Customer B:  3 tickets in 2 months   = 1.5 per month      the heavier user, although the count is smaller
```

## Is Poisson right? Check the spread

Poisson says that the variance equals the average. Real counts are usually more spread out, because customers differ in ways you did not measure.

**The check**: divide the sum of squared standardised residuals by the degrees of freedom. Near 1, Poisson is fine. Above about 1.5, your error bars are too small.

```python poisson_reg.py
import numpy as np, statsmodels.api as sm
rng = np.random.default_rng(167); n = 3000
seats = rng.gamma(2, 1, n); onboard = rng.integers(0, 2, n); months = rng.integers(1, 13, n)
hidden = rng.gamma(1.2, 1 / 1.2, n)                                      # differences we never recorded
tickets = rng.poisson(np.exp(0.2 + 0.2 * seats - 0.25 * onboard) * months * hidden)

X = sm.add_constant(np.c_[seats, onboard]); off = np.log(months)
pois = sm.GLM(tickets, X, family=sm.families.Poisson(), offset=off).fit()
rob  = sm.GLM(tickets, X, family=sm.families.Poisson(), offset=off).fit(cov_type="HC1")
nb   = sm.NegativeBinomial(tickets, X, offset=off).fit(disp=0)
print(f"spread check, should be near 1: {pois.pearson_chi2 / pois.df_resid:.1f}")
print(f"{'effect of onboarding (truth -22%)':36}{'estimate':>9}{'95% interval':>20}")
for name, m in {"Poisson": pois, "Poisson, robust errors": rob, "negative binomial": nb}.items():
    lo, hi = np.exp(np.asarray(m.conf_int())[2]) - 1
    print(f"{name:36}{np.exp(m.params[2]) - 1:9.0%}{lo:+13.0%} to {hi:+.0%}")
```

All three give a similar estimate. The plain Poisson interval is far too narrow: it claims a certainty that is not there. There are two easy fixes.

- **Poisson with robust errors**: keep the simple model and repair the error bars. A good default when you want the average effect.
- **Negative binomial**: adds one number for the extra spread. Better when you want to predict the *whole distribution*, such as the chance of more than 20 tickets.

## Too many zeros

70% of customers never contact support. A Poisson model with the same average would expect far fewer zeros. Ask *why* they are zero:

| Kind of zero | Example | Model |
|---|---|---|
| Two decisions: whether, then how much | Buy or not, then how many | **Hurdle** model |
| Two kinds of people: never-users, and users who happened to have none | People who do not own the product | **Zero-inflated** model |
| Only a very uneven rate | Quiet customers | Negative binomial is enough. Try it first |

```python hurdle.py
import numpy as np, statsmodels.api as sm
rng = np.random.default_rng(173); n = 40_000
t = rng.integers(0, 2, n)
buys = rng.random(n) < np.where(t, 0.066, 0.060)                        # the change brings in more buyers...
size = np.exp(rng.normal(np.where(t, 6.95, 7.00), 0.8, n))              # ...who spend slightly less
spend = buys * size
X = sm.add_constant(t)
a = sm.GLM(buys.astype(float), X, family=sm.families.Poisson()).fit(cov_type="HC1")
b = sm.GLM(spend[buys], X[buys], family=sm.families.Gamma(sm.families.links.Log())).fit(cov_type="HC1")
c = sm.GLM(spend, X, family=sm.families.Poisson()).fit(cov_type="HC1")
for name, m in {"whether they buy": a, "how much, if they buy": b, "spend per user, both together": c}.items():
    lo, hi = np.exp(m.conf_int()[1]) - 1
    print(f"{name:32}{np.exp(m.params[1]) - 1:+7.1%}   95% {lo:+.1%} to {hi:+.1%}")
```

Splitting the problem in two tells the story: more buyers, slightly smaller baskets. Notice the third line. Poisson regression also works for money, with zeros included, if you use robust errors. You need only the *average* to be right, not the distribution. It avoids the $\ln(1 + y)$ trick, whose answer changes with the currency.

:::warn "If they buy" is not a fair comparison
In a test, the second line compares buyers with buyers. The treatment changed *who* buys, so the two groups are no longer alike. Use that line to understand, and the third line to decide.
:::

## More than two categories

**Unordered** (which plan?): **multinomial logistic** regression. It is softmax with one set of coefficients for each category, compared with a baseline. A neural network's last layer is the same model.

**Ordered** (1 to 5 stars): **ordinal** regression. Imagine a hidden satisfaction score on a line, with four cut-off points. A coefficient moves people along the line, and so changes the chance of every star at once.

```text Why not just average the stars?
Often it is fine. But an average treats the step from 1 to 2 as equal to the step from 4 to 5.
And averages hide shape: all 3s, and half 1s with half 5s, both average 3.
```

## How to compare models

- **Nested models** (one is the other plus extra terms): likelihood ratio test.
- **Any models on the same outcome**: AIC, or better, prediction error on held-out data using the log score.
- **Look at the fit.** Simulate data from the model and compare it with the real data: is the share of zeros right? The largest value? The spread in small and large customers?

:::say Say it in the interview: "how would you model the number of orders per customer?"
"It's a count, so I'd start with Poisson regression with a log link, and an offset if customers were observed for different lengths of time. Then I'd check the spread. Order counts are nearly always more variable than Poisson allows, so I'd expect to move to a negative binomial, or to keep Poisson with robust errors if I only need the average effect. If there are many zeros, I'd ask whether they come from people who will never buy, which suggests a two-part model. I'd report effects as percentages, since that's what the log link gives."
:::

## Traps

- **Reading a log-link coefficient as an absolute change.** 0.2 means ×1.22, not +0.2.
- **Forgetting the offset.** Long-standing customers then look like heavy users.
- **Trusting plain Poisson error bars** without the spread check.
- **Dividing counts to make a rate and running linear regression.** 1 out of 2 and 500 out of 1,000 are both 50%, with very different certainty. Model the counts.

## Practice

:::qa [Count models|1] A Poisson regression has a coefficient of −0.10 for "price increased by ₹10". Interpret it.
$e^{-0.10} = 0.905$, so each ₹10 increase goes with about 9.5% fewer orders. Two such increases multiply: $0.905^2 = 0.82$, about 18% fewer.
:::

:::qa [Count models|2] Tickets per customer: mean 2, variance 11. What does this tell you?
Far more spread than Poisson, whose variance would be 2. Customers have different underlying rates. A negative binomial with $\text{var} = \mu + \mu^2/k$ gives $k = 4/9 = 0.44$: very uneven customers. Any Poisson p-value here would be much too optimistic, since the standard errors should be about $\sqrt{11/2} = 2.3$ times larger.
:::

:::qa [Count models|2] Why not take the log of (count + 1) and use linear regression?
The result depends on the "+1", which is arbitrary. If you measure in tens or in thousands you get different percentage effects. It also models the average of the log, not the log of the average, so turning predictions back gives biased totals. Poisson regression handles zeros directly.
:::

:::qa [Count models|3] Why is Poisson regression with robust errors valid even if the data is not Poisson, or not a count?
The estimate solves $\sum x_i(y_i - \mu_i) = 0$, which needs only the average to be specified correctly: $E[y \mid x] = e^{x\beta}$. The distribution affects efficiency and the ordinary standard errors, and robust errors repair the latter. This is called quasi- or pseudo-maximum likelihood, and is why economists use it for trade flows and spending.
:::

:::keys Key takeaways
- Choose the model from what values the outcome can take.
- With a log link, effects multiply. Report percentages.
- Use an offset for different observation times.
- Check the spread. Robust errors or a negative binomial are the usual repairs.
:::

## References

1. statsmodels. [Generalized linear models](https://www.statsmodels.org/stable/glm.html). Families, links and offsets, as used above.
2. scikit-learn. [Generalized linear models](https://scikit-learn.org/stable/modules/linear_model.html#generalized-linear-models). Poisson, Gamma and Tweedie regression for prediction.
