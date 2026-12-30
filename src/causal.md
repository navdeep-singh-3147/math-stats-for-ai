eb: Applied · 4 of 7
title: Causal inference
lead: How to estimate the effect of something you could not randomise. Potential outcomes, drawing the causal picture, what to control for and what never to, and five methods with the assumption each one asks you to defend.
meta: Runnable: did_iv.py, confound.py
---
## The question behind this page

Customers who chat with support renew at 90%, others at 70%. Does chat raise renewals by 20 points? Perhaps engaged customers both chat more and renew more. Perhaps customers with problems chat, and chat helps even more than it seems. The numbers alone cannot tell you. You need an argument about how the data came to be.

## The core problem

Each person has two **potential outcomes**: what happens with the treatment, $Y(1)$, and without, $Y(0)$. You see only one. The effect for one person is never observed, so we estimate an average:

$$\text{ATE} = E[Y(1) - Y(0)]$$

The raw comparison mixes two things:

$$\underbrace{E[Y \mid T{=}1] - E[Y \mid T{=}0]}_{\text{what you see}} = \underbrace{E[Y(1) - Y(0) \mid T{=}1]}_{\text{effect on the treated (ATT)}} + \underbrace{E[Y(0) \mid T{=}1] - E[Y(0) \mid T{=}0]}_{\text{selection bias}}$$

Selection bias is how different the groups would have been *anyway*. Randomisation makes it zero on average. Every method below is a different argument for why it is zero, or how to remove it.

## Draw the picture first

A **causal graph** (DAG) has an arrow from each cause to its effect. Three patterns tell you what to control for.

:::flow Three structures. Whether to control for the middle variable depends on the arrows.
n a1 b 15 20 90 44 | Chat | | Treatment.
n a2 r 65 100 130 50 | Engagement | confounder: control | Causes both. It opens a false path between chat and renewal. Control for it.
n a3 t 155 20 90 44 | Renewal | | Outcome.
n b1 b 270 20 90 44 | Chat | | Treatment.
n b2 a 320 100 130 50 | Issue solved | mediator: leave | On the path from cause to effect. Controlling for it removes part of the effect you want to measure.
n b3 t 410 20 90 44 | Renewal | | Outcome.
n c1 b 525 20 90 44 | Chat | | Treatment.
n c2 r 575 100 130 50 | Got a survey | collider: never | Caused by both. Controlling for it, or selecting on it, creates a false association where none existed.
n c3 t 665 20 90 44 | Renewal | | Outcome.
e a2 a1
e a2 a3
d a1 a3 ?
e b1 b2
e b2 b3
e c1 c2
e c3 c2
d c1 c3 ?
:::

The **backdoor rule**: control for a set of variables that blocks every path into the treatment, and includes nothing the treatment caused. "Control for everything we have" is a wrong answer.

```python confound.py
import numpy as np, statsmodels.api as sm
rng = np.random.default_rng(31)
n = 200_000
ols = lambda y, *x: sm.OLS(y, sm.add_constant(np.column_stack(x))).fit().params[1]

engaged = rng.normal(size=n)                                   # confounder
chat    = (0.8 * engaged + rng.normal(size=n) > 0).astype(float)
solved  = 0.6 * chat + rng.normal(size=n)                      # mediator
renew   = 0.5 * solved + 0.2 * chat + 0.7 * engaged + rng.normal(size=n)
survey  = chat + renew + rng.normal(size=n)                    # collider

print("true total effect: 0.2 + 0.6 x 0.5    = 0.50")
print(f"no controls                           = {ols(renew, chat):.2f}")
print(f"control confounder (right)            = {ols(renew, chat, engaged):.2f}")
print(f"  ... and the mediator                = {ols(renew, chat, engaged, solved):.2f}")
print(f"  ... and the collider                = {ols(renew, chat, engaged, survey):.2f}")
```

Only one of the four is right. Adding the collider even flips the sign.

## Five methods, and the assumption behind each

| Method | Idea | You must defend | Classic use |
|---|---|---|---|
| Matching, weighting, regression | Compare like with like on observed variables | No unmeasured confounders | Rich customer data |
| Difference in differences | Compare the *changes* of two groups | Parallel trends | A launch in some cities |
| Regression discontinuity | Compare just above and just below a cut-off | Nobody controls which side they land on | Credit score rules, discounts from ₹999 |
| Instrumental variables | Use something random that nudges the treatment | It affects the outcome only via the treatment | Randomised encouragement |
| Synthetic control | Build a weighted twin from untreated units | The twin would have continued to match | One city or country treated |

### Matching and propensity scores

The **propensity score** is the chance of being treated given what you know. Matching on it, or weighting treated people by $1/e(x)$ and others by $1/(1-e(x))$, balances the observed variables. Check the balance afterwards with standardised mean differences, aiming for below 0.1. Check **overlap** too: if some customers were certain to be treated, there is no one to compare them with. **Doubly robust** estimators combine an outcome model with weighting, and are right if either of the two is right.

It cannot fix what you did not measure. Always add a sensitivity analysis: how strong would a hidden confounder have to be to erase the effect?

### Difference in differences

```text Example: a loyalty programme launched in Pune, not in Nagpur
Orders per user      Before   After    Change
Pune (launched)        10       14       +4
Nagpur (not)            8        9       +1

After only      14 - 9 = 5      wrong: Pune was already higher
Pune only       14 - 10 = 4     wrong: something lifted both cities
Difference in differences       4 - 1 = 3
```

It assumes that without the launch Pune would have changed by the same amount as Nagpur. Support this with several earlier periods where the two moved together. As a regression, it is the coefficient of (treated × after). Cluster standard errors by city. If units adopt at different times, the ordinary two-way fixed effects regression can mislead, because early adopters act as controls for later ones. Use estimators designed for staggered adoption, such as Callaway and Sant'Anna.

### Regression discontinuity

Orders above ₹999 get free delivery. Customers with baskets of ₹990 and ₹1,010 are nearly the same, so a jump in repeat purchases at ₹999 is the effect of free delivery, *for baskets near ₹999*. But people add items to reach the threshold, so check whether baskets bunch just above it. If they do, the assumption fails.

### Instrumental variables

An **instrument** affects the treatment, and affects the outcome only through it. With a yes/no instrument $Z$, the Wald estimate is

$$\frac{E[Y \mid Z{=}1] - E[Y \mid Z{=}0]}{E[T \mid Z{=}1] - E[T \mid Z{=}0]}$$

It gives the effect on **compliers**, those the instrument actually moved. A weak instrument (first-stage F below about 10 is the old rule, and modern advice is much stricter) gives wild answers.

```python did_iv.py
import numpy as np
rng = np.random.default_rng(37)
n = 100_000

# Randomly emailed users are nudged toward an online course. Motivation is never observed.
motiv = rng.normal(size=n)
email = rng.integers(0, 2, n)
took  = (motiv + 0.8 * email + rng.normal(size=n) > 1).astype(float)
sales = 3.0 * took + 2.0 * motiv + rng.normal(0, 2, n)

naive = sales[took == 1].mean() - sales[took == 0].mean()
itt   = sales[email == 1].mean() - sales[email == 0].mean()
first = took[email == 1].mean() - took[email == 0].mean()
print(f"true effect of the course             3.00")
print(f"takers minus non-takers               {naive:.2f}   motivation mixed in")
print(f"effect of being EMAILED (ITT)         {itt:.2f}")
print(f"share moved by the email              {first:.2f}")
print(f"instrumental estimate, ITT / share    {itt / first:.2f}")
```

## A sceptic's checklist

Before you believe any observational effect, including your own:

:::walk
1. **State the experiment you wish you had run.** Who, what, when, compared with what? This is called emulating a target trial.
2. **Draw the graph** and list what you cannot measure.
3. **Check timing.** Causes must come before effects, and controls before treatment.
4. **Run a placebo test.** Apply the method where the effect must be zero: an earlier date, an unaffected product.
5. **Vary the analysis**: other controls, other windows. An effect that appears only in one version is fragile.
6. **Bound the hidden confounder.**
:::

:::say Say it in the interview: "how would you measure the effect of a TV campaign?"
"You cannot randomise individuals, so I'd randomise regions if marketing agrees: run the ads in some cities and not others, matched on past sales. With few cities I'd use synthetic control or difference in differences. The key assumption is that the treated cities would have kept following their comparison group, so I'd show that over the previous year and run a placebo with a fake start date. If the campaign has already gone national, the evidence is weaker: I'd use a time-series model with predictors that the campaign could not affect, and say plainly that any other event in the same weeks would be mixed in."
:::

## Worked by hand

### Seeing both worlds

Imagine that we could see each customer both with and without a phone call. (We never can. That is the whole problem.)

| Customer | Buys if called | Buys if not | True effect | Actually called? | We see |
|---|---|---|---|---|---|
| A | 1 | 1 | 0 | Yes | 1 |
| B | 1 | 1 | 0 | Yes | 1 |
| C | 1 | 0 | +1 | Yes | 1 |
| D | 1 | 0 | +1 | No | 0 |
| E | 0 | 0 | 0 | No | 0 |
| F | 0 | 0 | 0 | No | 0 |

```text Compare truth and appearance
True average effect          (0+0+1+1+0+0)/6     = +0.33
What the data shows          called 3/3, not called 0/3     = +1.00
Why?  Sales staff called the keen customers. A and B would have bought anyway.
```

The gap between 1.00 and 0.33 is **selection bias**. Randomly choosing whom to call would spread customers like A and B evenly over both groups.

### Matching by hand

Did a training course raise sales? Those who took it were more experienced. So compare each person with someone who has the *same* experience.

| Experience | Took it: sales | Did not: sales | Difference |
|---|---|---|---|
| 1 year | 20 | 18 | +2 |
| 3 years | 30 | 27 | +3 |
| 5 years | 42 | 38 | +4 |

The average difference is +3. A raw comparison, where course-takers are mostly 5-year people, might show +15. Matching fixes experience, but not *motivation*, which nobody recorded. Always name what you could not match on.

### Difference in differences, drawn in words

:::walk
1. Pune's sales went from 100 to 130 after new packaging. Is the effect +30?
2. Nagpur, with the old packaging, went from 80 to 95 in the same months. So +15 would have happened anyway: a festival, perhaps.
3. The effect is 30 − 15 = **+15**.
4. **Check the assumption**: did the two cities move in step in the months *before*? If Pune was already growing faster, the answer is wrong.
:::

### Instrument: a lottery you did not run

A bank offers a savings app. You want its effect on savings, but careful people choose it. By chance, half the customers got a reminder SMS.

```text Follow the SMS, not the choice
                        SMS       No SMS     Difference
Installed the app       40%         20%        20 points
Average savings      ₹5,400      ₹5,000          ₹400

The SMS raised savings by ₹400 on average, but it changed behaviour for only 20% of people.
So for those it moved, the app's effect is 400 / 0.20 = ₹2,000.
```

This works only if the SMS affects savings *through the app alone*. If the message itself reminded people to save, the answer is too high.

### Regression discontinuity in one picture of numbers

Students with 60 marks or more get a scholarship. Look closely at the line.

| Marks | 57 | 58 | 59 | **60** | 61 | 62 |
|---|---|---|---|---|---|---|
| **Finish the degree** | 70% | 71% | 72% | **81%** | 82% | 83% |

Marks raise completion by 1 point each. Between 59 and 60 it jumps by 9. One of those is the extra mark, so the scholarship adds about 8 points. A student with 59 and one with 60 are practically the same, and that is what makes the comparison fair.

## Going deeper

### What identification needs, stated precisely

| Assumption | In symbols | In words |
|---|---|---|
| Consistency | $Y = Y(T)$ | The treatment is well defined: one version of it |
| Exchangeability | $Y(1), Y(0) \perp T \mid X$ | Given $X$, treatment is as good as random |
| Overlap | $0 < P(T{=}1 \mid X) < 1$ | Every kind of person could have gone either way |

With all three, $E[Y(1)] = E_X\big[E[Y \mid T{=}1, X]\big]$. This is the **adjustment formula**: predict each person's outcome under treatment, then average over *everyone's* $X$. The first assumption fails more often than people expect. "The effect of obesity" is unclear, because losing weight through exercise and through illness are different treatments.

### Three estimators of the same effect

```python aipw.py
import numpy as np
from sklearn.linear_model import LinearRegression, LogisticRegression
rng = np.random.default_rng(113)

def run(n=4000):
    x = rng.normal(size=(n, 2))
    e = 1 / (1 + np.exp(-(0.8 * x[:, 0] + 0.6 * (x[:, 1] ** 2 - 1)))); t = rng.random(n) < e
    y = 2.0 * t + 1.5 * x[:, 0] + x[:, 1] ** 2 - x[:, 1] + rng.normal(size=n)         # the outcome bends in x2
    raw = y[t].mean() - y[~t].mean()
    good_y, bad_y = np.c_[x, x ** 2], x
    good_e, bad_e = np.c_[x, x ** 2], x
    def aipw(Fy, Fe):
        m1 = LinearRegression().fit(Fy[t], y[t]).predict(Fy); m0 = LinearRegression().fit(Fy[~t], y[~t]).predict(Fy)
        p = LogisticRegression(C=1e6).fit(Fe, t).predict_proba(Fe)[:, 1]
        return (m1 - m0).mean(), (t * y / p).mean() - (~t * y / (1 - p)).mean(), (m1 - m0 + t * (y - m1) / p - ~t * (y - m0) / (1 - p)).mean()
    (o1, w1, d1), (o2, _, d2), (_, w3, d3) = aipw(good_y, good_e), aipw(bad_y, good_e), aipw(good_y, bad_e)
    _, _, d4 = aipw(bad_y, bad_e)
    return raw, o1, o2, w1, w3, d1, d2, d3, d4
r = np.array([run() for _ in range(300)]).mean(0)
print("true effect 2.00     raw difference %.2f" % r[0])
print("outcome model        right %.2f   wrong %.2f" % (r[1], r[2]))
print("weighting            right %.2f   wrong %.2f" % (r[3], r[4]))
print("doubly robust        both right %.2f   outcome wrong %.2f   weights wrong %.2f   both wrong %.2f" % tuple(r[5:]))
```

"Doubly robust" means that one of the two models may be wrong. With both wrong, it is wrong too. **Double machine learning** uses this estimator with flexible models, and **cross-fitting** (predicting each fold with models trained on the others) so that overfitting does not leak into the effect.

### Deriving difference in differences

Write untreated outcomes as $Y_{it}(0) = \alpha_i + \lambda_t + \varepsilon_{it}$: a level for each unit and a shock for each period. The change over time removes $\alpha_i$. The difference between groups then removes $\lambda_t$. What remains is the effect. The method fails precisely when the period shock differs between groups. It also depends on scale: trends that are parallel in rupees are not parallel in logs, unless the levels are equal. Choose the scale before looking.

### Synthetic control, step by step

:::walk
1. Collect the outcome for the treated unit and many untreated ones, over a long period before the change.
2. Find weights, not negative and summing to 1, that make the weighted average follow the treated unit *before* the change.
3. Project it forward. The gap afterwards is the effect.
4. **Placebo in space**: pretend each untreated unit was treated, and compute its gap. Your unit's ratio of after-gap to before-gap should stand out.
:::

With 19 untreated units, the smallest possible p-value is 1/20 = 0.05. If no combination follows the treated unit well beforehand, stop: the method has nothing to offer.

### Sensitivity: how strong must a hidden confounder be?

The **E-value** is the smallest risk ratio that an unmeasured confounder must have with *both* treatment and outcome to explain away the result: $E = RR + \sqrt{RR(RR-1)}$.

```text Example: chat users renew 1.3 times as often, after adjustment
E-value = 1.3 + sqrt(1.3 x 0.3) = 1.92
A hidden factor would need to make chat 1.9 times likelier AND renewal 1.9 times likelier.
Known drivers such as tenure have ratios of about 1.5, so this result is moderately robust.
Compare with the strongest confounder you did measure. That is the useful benchmark.
```

### Mediation: splitting an effect

"Did the redesign work *because* pages load faster?" You need the direct effect and the effect through load time. Randomising the redesign does **not** randomise load time, so the usual approach of adding it as a control can be biased by anything that affects both speed and conversion. The clean answer is a second experiment that changes load time by itself.

## Traps

- **"We controlled for 50 variables so it is causal."** Causal claims come from design, not from the number of controls.
- **Conditioning on something after treatment**: analysing only users who stayed, clicked or replied.
- **Reading other coefficients causally.** A regression built to estimate one effect does not give valid effects for its controls (the Table 2 fallacy).
- **Feature importance as cause.** A predictive model can use the thermometer to predict the fever.

## Practice

:::qa [Causal|1] Ice cream sales and drownings are correlated. Explain in causal terms.
Hot weather is a confounder: it raises both. Controlling for temperature should remove the association. The general checklist for a correlation is: A causes B, B causes A, a common cause, selection of the sample, or chance.
:::

:::qa [Causal|2] Premium users have 3 times the engagement of free users. The PM concludes premium features drive engagement. What do you say?
Engaged users are more likely to pay, so the direction may be reversed. Options: a randomised free trial of premium; the days just before and after upgrading compared with similar users who did not upgrade; or an eligibility rule that gives a natural cut-off. A free trial offered at random is cleanest, analysed by offer (intention to treat), not by take-up.
:::

:::qa [Causal|2] What is the difference between ATE, ATT and CATE?
ATE is the average effect if everyone were treated. ATT is the average for those who actually were. CATE is the average for a subgroup, such as new users. They differ when effects vary and treatment is chosen. For "should we roll it out to all?", you want the ATE. For "was the programme worth it?", the ATT.
:::

:::qa [Causal|3] Low birth-weight babies of smokers survive better than low birth-weight babies of non-smokers. Is smoking protective?
No. Birth weight is a collider. Low weight can come from smoking or from more serious conditions. Among low-weight babies, those of non-smokers are more likely to have the serious cause. Conditioning on birth weight creates the reversed association. Compare all babies, without splitting by weight.
:::

:::qa [Causal|3] Parallel trends held before the launch. Does that prove the assumption?
No. The assumption is about what *would have* happened after the launch, which you cannot observe. Matching earlier trends make it more believable, and a test of prior trends has low power, so "not significant" is weak support. Also look for anything else that happened to one group at the launch date, show an event-study plot, and report how large a violation would overturn the result.
:::

:::keys Key takeaways
- What you see = effect + selection bias. Every method is an argument about the second term.
- Control for confounders. Leave mediators alone. Never condition on colliders.
- Name the method *and* the assumption you must defend.
- Placebo tests and sensitivity analysis earn trust.
:::

## References

1. Hernán and Robins. [Causal Inference: What If](https://miguelhernan.org/whatifbook). Free book. Part I covers randomised and observational studies, effect modification and causal diagrams.
2. Peng Ding. [A First Course in Causal Inference](https://arxiv.org/abs/2305.18793). Lecture notes, including the Yule-Simpson paradox and the Berkeley admissions data.
3. Hardt and Recht. [Causality chapter, Fairness and Machine Learning](https://fairmlbook.org/causal.html). An accessible route from Berkeley admissions to causal models.
