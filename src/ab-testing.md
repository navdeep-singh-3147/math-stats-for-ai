eb: Applied · 1 of 7
title: A/B testing, end to end
lead: The full life of an experiment, from a vague idea to a launch decision, in the order an interviewer will walk you through it. One worked case runs through the page.
meta: Runnable: ab_analysis.py | 2 simulators
---
## The case we will use

A food delivery app wants to show the delivery fee on the restaurant list, where today it appears only at checkout. The product manager believes it builds trust. Finance fears fewer orders. You are asked to test it.

:::flow The life of an experiment. The two coral boxes are where most real tests go wrong.
n a b 15 20 135 66 | 1 Hypothesis | and mechanism | What will change, for whom, why. A mechanism tells you which metrics should move first.
n b b 165 20 135 66 | 2 Metrics | primary, guardrail | One primary metric to decide on. Guardrails that must not get worse. Diagnostics that explain.
n c b 315 20 135 66 | 3 Unit | who is randomised | Usually the user. Use the store, region or time slot when users affect each other.
n d a 465 20 135 66 | 4 Size | MDE, days | Decide the smallest effect worth finding, then the sample and duration. Fix them before starting.
n e r 615 20 130 66 | 5 Checks | A/A, SRM | Verify assignment and logging before reading any result.
n f r 615 130 130 66 | 6 Run | no early stop | Full weeks. Watch guardrails for harm, do not stop on a good primary.
n g t 465 130 135 66 | 7 Analyse | effect + interval | The analysis you wrote down in advance, then exploration labelled as such.
n h t 315 130 135 66 | 8 Decide | ship, iterate, stop | Weigh the interval against cost, risk and strategy.
n i bx 165 130 135 66 | 9 Learn | record, replicate | Keep losing results as well. Hold back a small group to measure long-term effects.
e a b
e b c
e c d
e d e
e e f
e f g
e g h
e h i
:::

## 1 and 2: hypothesis and metrics

**Hypothesis:** "Showing the fee early removes surprise at checkout. Fewer people will open a cart, more of those carts will complete, and orders per user will not fall."

| Role | Metric | Why |
|---|---|---|
| Primary | Orders per user over 14 days | Captures the net result of both effects |
| Guardrail | Gross margin per user, cancellations, page load time | Harm we would not accept |
| Diagnostic | Restaurant page views, cart rate, cart completion | Test the mechanism |

A good primary metric is **sensitive** (moves within the test), **aligned** with long-term value, and **hard to game**. Cart completion alone would be a poor primary. It would rise simply because hesitant users no longer open a cart, which is a change in *who* is in the denominator.

:::warn Beware of ratio metrics whose denominator the treatment can change
Completed carts per cart started can go up while orders go down. Prefer metrics per randomised user.
:::

## 3: the randomisation unit

Randomise by **user**, using a hash of the user ID and the experiment name, so that one person always sees the same version. Consider the alternatives aloud:

- **Page view or session**: more units, but the same person sees both versions. Fine for invisible changes such as ranking latency.
- **Device or cookie**: one person may count as several.
- **City or time slot**: needed when users compete for the same drivers or stock. See [the hard parts](#ab-advanced).

Analyse at the level you randomised, or correct for the difference.

## 4: size and duration

:::sim ssSim | Simulator · How many users, how many days? | 5% significance, two-sided
:::

```text Example: sizing our test
Orders per user in 14 days: mean 1.20, standard deviation 2.1
Smallest change worth acting on: 2% relative, so δ = 0.024
n = 16 x 2.1² / 0.024² = 16 x 4.41 / 0.000576 = 122,500 users per arm

40,000 new eligible users enter per day over the first days, fewer later.
Enrol for 7 days, then follow each user for 14: three weeks in total.
```

Where does the MDE come from? From business value, not from a table: "2% more orders is worth about ₹3 crore a year, and the feature costs ₹20 lakh to maintain, so 2% is well worth finding. Below 0.5% we would not care." Run at least one full week, preferably two, because weekend users differ from weekday users.

## 5: is the experiment healthy?

A **sample ratio mismatch** (SRM) is when the split you got is not the split you asked for. It is the most useful single check. Microsoft reported that around 6% of its A/B tests had one [[1]].

```text Example: is 50.4% to 49.6% a problem?
Expected 50/50. Observed: 100,800 and 99,200.
Chi-square = (800²/100,000) x 2 = 12.8,  p = 0.0003
Yes. Stop reading the results and find the cause.
With 1,008 and 992 the same percentages give chi-square = 0.13. Perfectly normal.
```

Use a strict threshold such as $p < 0.001$, because you run this check on every test. Common causes: a redirect that loses some users, a crash in the new version, bot filters that affect one arm more, or users logged only after something the treatment slows down. If the lost users differ from the rest, every metric is biased.

An **A/A test** gives both groups the same product. Its p-values should be spread evenly from 0 to 1, and significant in about 5% of runs.

## 6: do not peek

Each look at the data is another chance for noise to cross the line.

:::sim peekSim | Simulator · Peeking at an A/A test | there is no real effect here
:::

With 10 looks, a nominal 5% error rate becomes roughly 19%. Three honest options:

1. **Fixed horizon.** Decide once, at the planned end. Look earlier only for harm.
2. **Group sequential.** Plan a few looks with a stricter threshold. O'Brien-Fleming is very strict early and close to 1.96 at the end.
3. **Always-valid inference.** p-values and intervals that stay correct whenever you stop, at the cost of being wider. Johari, Pekelis and Walsh developed this for continuous monitoring in a commercial testing platform [[2]].

## 7: analyse

```python ab_analysis.py
import numpy as np
from scipy import stats
rng = np.random.default_rng(36)
n = 122_500

# Each user has their own ordering habit. Carts fall, completion rises.
habit = rng.gamma(0.45, 1/0.45, 2 * n)
arm = rng.integers(0, 2, 2 * n)
carts = rng.poisson(np.where(arm, 1.82, 2.00) * habit)
orders = rng.binomial(carts, np.where(arm, 0.677, 0.600))
margin = orders * 62 + (orders > 0) * rng.normal(0, 40, 2 * n)

nA, nB = np.sum(arm == 0), np.sum(arm == 1)
print("SRM check: p =", round(stats.chisquare([nA, nB]).pvalue, 3))

def compare(name, x):
    a, b = x[arm == 0], x[arm == 1]
    d = b.mean() - a.mean(); se = np.sqrt(a.var(ddof=1)/len(a) + b.var(ddof=1)/len(b))
    base = a.mean(); p = 2 * stats.norm.sf(abs(d / se))
    print(f"{name:24}{base:8.3f} ->{b.mean():8.3f}   {d/base:+6.2%}  [{(d-1.96*se)/base:+.2%}, {(d+1.96*se)/base:+.2%}]   p {('= %.4f' % p) if p >= 1e-4 else '< 0.0001'}")

compare("orders per user (primary)", orders)
compare("margin per user (guard)", margin)
compare("carts per user (diag)", carts)
for a in (0, 1):
    print(f"   completion, arm {'AB'[a]}: {orders[arm == a].sum() / carts[arm == a].sum():.1%}")
```

Read the output in this order: SRM first, then the primary metric with its interval, then guardrails, then diagnostics. Carts fell and completion rose, as the hypothesis predicted. When the mechanism shows up in the diagnostics, the headline deserves more trust.

The interval for a relative change here treats the baseline as fixed. With this much data that is a fine approximation. The exact version uses the delta method.

## 8: decide

| Primary metric interval | Guardrails | Decision |
|---|---|---|
| Entirely above zero, and the low end is worthwhile | Fine | Ship |
| Entirely above zero, but the low end is trivial | Fine | Ship if cheap to maintain |
| Straddles zero, narrow | Fine | No meaningful effect. Decide on cost and strategy |
| Straddles zero, wide | Any | Not enough information. Rerun larger, or drop it |
| Above zero | One clearly worse | Quantify the trade. Agree on an exchange rate, ideally beforehand |
| Below zero | Any | Do not ship. Learn why |

:::say Say it in the interview: closing the case
"The split is healthy. Orders per user rose by about 2.6%, somewhere between 1.2% and 4%. Margin moved with it, and the diagnostics match the mechanism: fewer carts, better completion. I'd ship. I'd keep a 5% holdback for two months, because seeing fees early might train people to look for free-delivery restaurants, and that would take longer than two weeks to show. What would change my mind is evidence that margin per user in the holdback comparison starts to fall."
:::

## Worked by hand

### From raw rows to a decision

You receive a table with one row per user. Here is what to do with it, in order.

| user_id | group | country | orders | revenue |
|---|---|---|---|---|
| 101 | control | IN | 0 | 0 |
| 102 | treatment | IN | 1 | 450 |
| 103 | treatment | US | 2 | 1,900 |

:::walk
1. **One row per user?** Count rows and distinct users. If a user appears twice, or in both groups, stop and fix it.
2. **Count the groups.** 50,120 and 49,880. Expected 50,000 each: chi-square = 0.58, $p = 0.45$. A healthy split.
3. **Summarise each group.** Buyers: 2,506 (5.00%) and 2,644 (5.30%).
4. **Difference**: 0.30 points, a relative lift of 6%.
5. **Standard error**: √(0.05 × 0.95/50,120 + 0.053 × 0.947/49,880) = 0.00140.
6. **Interval**: 0.30 ± 1.96 × 0.14 = 0.03 to 0.57 points. **z** = 2.15, $p = 0.03$.
7. **Guardrails**: refunds and load time unchanged.
8. **Decide**, and say it in words.
:::

```text The message you send
"The new page raised conversion from 5.0% to 5.3%. The true gain is probably between 0.03 and 0.57 points.
 At our volume that is somewhere between 300 and 5,700 extra buyers per million visitors.
 Refunds and speed did not change. I recommend launching, and keeping 5% on the old page for a month."
```

### Choosing the metric: three wrong turns

| Proposed metric | What goes wrong | Better |
|---|---|---|
| Clicks on the new button | It is new, so of course people click it | Completed purchases per user |
| Conversion among users who opened the page | The change may alter who opens it | Per user assigned to the test |
| Total revenue | One big order decides it | Revenue per user, extreme values capped |

### Why peeking breaks a test

Think of flipping a fair coin and claiming that it is biased. If you must decide after exactly 100 flips, you are rarely fooled. But if you may stop *whenever heads are ahead by enough*, sooner or later a lucky streak appears, and you stop right there. You have not found a biased coin. You have waited for luck.

### How long will it take? A back-of-envelope method

```text Example: will this test be possible?
Conversion 4%, and you want to detect a 10% relative lift: from 4.0% to 4.4%
Variance            0.04 x 0.96                      = 0.0384
Effect squared      0.004²                           = 0.000016
Users per group     16 x 0.0384 / 0.000016           = 38,400
Both groups         76,800
At 5,000 visitors a day:  15.4 days, so run 3 full weeks.
```

## Going deeper

### Writing the analysis plan

One page, written before launch. In an interview, offering to write this is a strong sign of experience.

```text Template, filled in for the delivery fee test
Hypothesis      Showing the fee on the list raises orders per user, by removing checkout surprise.
Population      Logged-in users in 12 cities who open the list. Staff and test accounts excluded.
Unit, split     User, 50/50, hash(user_id + "fee_list_v1").
Exposure        Counted from the first list view, in both arms.
Primary         Orders per user, 14 days from exposure. Two-sided, 5%.
Guardrails      Margin per user (not worse than -1%), p95 list load time (+50 ms), cancellations.
Size            122,500 per arm for a 2% lift, 80% power. Enrol 7 days, read on day 21.
Outliers        Orders capped at the 99.9th percentile of control.
Segments        New vs returning only. Everything else is exploratory.
Decision        Ship if the interval excludes 0 and guardrails hold. If neutral, do not ship.
Early stop      Only for harm: margin below -3% with p < 0.001.
```

### How hashing gives a random split

`hash(user_id + experiment_name) mod 1000` places each user in one of 1,000 buckets. It needs no stored assignment, so any service computes the same answer. The **salt** (the experiment name) matters. Without it, the same users would share treatment in every test, and a leftover effect from one test would contaminate the next.

```text Example: check that two tests are independent
Users in both tests:       Test 2 A      Test 2 B
   Test 1 A                 25,130        24,870
   Test 1 B                 24,950        25,050
Expected 25,000 in each. Chi-square = 1.30 with 1 degree of freedom, p = 0.25. Fine.
```

### Group sequential boundaries in practice

| Look (of 5) | Pocock, z needed | O'Brien-Fleming, z needed |
|---|---|---|
| 1 | 2.41 | 4.56 |
| 2 | 2.41 | 3.23 |
| 3 | 2.41 | 2.63 |
| 4 | 2.41 | 2.28 |
| 5 | 2.41 | 2.04 |

Both keep the overall error at 5%. Pocock makes early stopping easy, but you pay for it at the end. O'Brien-Fleming stops early only for overwhelming effects, and its final threshold is close to 1.96, so it is the usual choice. **Alpha spending** (Lan-DeMets) generalises this: you decide how much of the 5% to use by each fraction of the data, so looks need not be equally spaced or fixed in number.

```python sequential.py
import numpy as np
rng = np.random.default_rng(107); R = 400_000
inc = rng.normal(size=(R, 5)); k = np.arange(1, 6); base = inc.cumsum(1) / np.sqrt(k)
B = {"1.96 at every look": np.full(5, 1.96), "Pocock": np.full(5, 2.413), "O'Brien-Fleming": 2.040 * np.sqrt(5 / k)}
drift = 2.8 * np.sqrt(k / 5)                                     # effect a fixed test finds with 80% power
print(f"{'rule':22}{'false alarms':>13}{'power':>8}{'data used if effect is real':>30}")
for name, b in B.items():
    z = base + drift; hit = z > b; first = np.where(hit.any(1), hit.argmax(1), 4)
    print(f"{name:22}{np.mean((abs(base) > b).any(1)):13.1%}{hit.any(1).mean():8.0%}{np.mean(first + 1) / 5:30.0%}")
```

O'Brien-Fleming keeps almost all the power of a fixed test and still finishes early on average when the effect is real.

### Triggered analysis, with numbers

If only 10% of users reach the changed screen, the other 90% add noise and no signal. Analysing only the triggered users shrinks the sample 10-fold, but the effect among them is 10 times larger. Since required $n \propto 1/\delta^2$, you need 100 times fewer users in the analysis, or 10 times fewer enrolled. Two conditions: the trigger must be computed the same way in both arms, and the treatment must not affect whether people trigger. Check SRM *on the triggered users*.

### Metric sensitivity is measurable

Collect 50 or more past experiments with believable outcomes. For each candidate metric, record how often it moved in the known-good direction and how large its $z$ was. Choose the metric with the highest average $z$ that agrees with the long-term outcome. This turns "which metric should we use?" from an argument into an analysis.

## Traps

- **Twyman's law**: a figure that looks surprising is usually wrong. A 20% gain from a colour change is a logging bug until proven otherwise.
- **Changing the primary metric after seeing results.**
- **Novelty and learning effects.** Plot the daily difference by days since each user's first exposure.
- **Diluted analysis.** If only 10% of users ever reach the changed page, analyse those who reached it in *both* arms (triggered analysis), then scale back to the total.
- **Survivor filters.** Analysing "users who ordered" conditions on an outcome.

## Practice

:::qa [A/B testing|1] How long should an A/B test run?
Long enough to reach the planned sample size, rounded up to whole weeks. The sample comes from baseline, MDE, significance and power. Add the observation window if the metric needs one: a 14-day metric needs 14 days after the last user joins. Not "until it is significant".
:::

:::qa [A/B testing|1] You have a p-value of 0.03 but the sample ratio check fails. What do you do?
Do not trust the result. Investigate by browser, app version, day and entry point to find where users go missing. Fix it and rerun. Reweighting to 50/50 does not help, because the missing users are probably not random.
:::

:::qa [A/B testing|2] Conversion is up 2%, average order value is down 3%. Ship?
First compute the net: $1.02 \times 0.97 = 0.989$, so revenue per user is down about 1%. Then test revenue per user directly, with an interval. The likely story is that the change attracted additional small orders, which lowers the average without anyone spending less. Check whether orders above the old average were preserved. Decide on revenue or margin per user, not on either component.
:::

:::qa [A/B testing|2] Your test needs 1.2 million users per arm, and you get 20,000 a day. What are your options?
At 120 days it is not feasible as designed. In rough order: reduce variance with CUPED or stratification; choose a more sensitive metric closer to the change, once you have shown it predicts the final one; analyse only triggered users; accept a larger MDE; use a bolder variant with a larger effect; use a paired or within-user design such as interleaving for ranking. If none work, decide by judgement and say so, rather than running an underpowered test.
:::

:::qa [A/B testing|3] The effect was +5% in week 1 and +1% in week 2. What is happening?
Three candidates. **Novelty**: existing users tried it because it was new. Check whether new users show a stable effect. **A change in mix**: week 1 contains more heavy users, because they show up first. Analyse by days since exposure and by cohort. **Noise**: check whether the two weekly intervals even differ. For the launch decision I would lean on the later, stabilised effect and extend the test if it matters.
:::

:::keys Key takeaways
- One primary metric per randomised user, and guardrails agreed in advance.
- Size from the smallest effect worth having: $16\sigma^2/\delta^2$ per arm.
- Check SRM before reading anything.
- Fixed end date, or a method built for early looks.
- End with a decision and what would change it.
:::

## References

1. Microsoft Experimentation Platform. [Diagnosing sample ratio mismatch in A/B testing](https://www.microsoft.com/en-us/research/articles/diagnosing-sample-ratio-mismatch-in-a-b-testing/). Causes, diagnosis and the 6% figure. The underlying paper is Fabijan et al., KDD 2019.
2. Johari, Pekelis and Walsh. [Always valid inference: bringing sequential analysis to A/B testing](https://arxiv.org/abs/1512.04922). They show ordinary p-values are unreliable under continuous monitoring and derive versions that hold at any stopping time.
3. Kohavi, Deng and Vermeer. [A/B testing intuition busters](https://exp-platform.com/abtestingintuitionbusters/). KDD 2022. Common misunderstandings, including post-hoc power.
