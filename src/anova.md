eb: Statistics · 6 of 11
title: ANOVA and designing experiments
lead: Comparing three or more groups, testing several changes at once, and arranging an experiment so that a small budget gives a clear answer. With every sum of squares worked out by hand.
meta: Runnable: factorial.py
---
## The question behind this page

You have three checkout designs. Testing A against B, B against C and A against C gives three chances to be fooled. And if you also want to test two prices, must you run separate tests, one after the other? ANOVA answers the first question. A factorial design answers the second, using *fewer* users.

## The idea: compare two kinds of variation

**ANOVA** means analysis of variance, but it tests *means*. It asks:

> Are the group averages further apart than the noise inside the groups would produce by itself?

:::walk
1. Measure how far the group averages are from each other: variation **between** groups.
2. Measure how scattered people are inside each group: variation **within** groups.
3. Divide the first by the second. This is the **F ratio**.
4. If the groups are really the same, F is near 1. If it is much larger, some group is different.
:::

## Worked by hand

Three designs, four users each, time to pay in seconds.

| Design | Times | Mean |
|---|---|---|
| A | 20, 22, 24, 26 | 23 |
| B | 24, 26, 28, 30 | 27 |
| C | 19, 21, 21, 23 | 21 |

The overall mean is $(23 + 27 + 21)/3 = 23.67$.

```text Step by step
Between    4 users x [(23 - 23.67)² + (27 - 23.67)² + (21 - 23.67)²]
           = 4 x [0.44 + 11.11 + 7.11]            = 74.67
           degrees of freedom: 3 groups - 1       = 2          mean square = 37.33

Within     A: 9+1+1+9 = 20     B: 9+1+1+9 = 20     C: 4+0+0+4 = 8
           total                                  = 48
           degrees of freedom: 12 users - 3       = 9          mean square = 5.33

F          37.33 / 5.33                           = 7.0
p-value    from the F distribution with 2 and 9   = 0.015
Share explained (η²)   74.67 / (74.67 + 48)       = 61%
```

The conclusion so far is only "not all three are equal".

### Which ones differ?

Follow with **Tukey's test**, which compares all pairs and keeps the overall error at 5%. Here two averages must differ by more than about 4.6 seconds.

```text Pairs
B - C = 6     more than 4.6     different
B - A = 4     less              cannot tell
A - C = 2     less              cannot tell
```

"B is slower than C. A lies between them, and we cannot separate it from either." It is a common and honest result.

## What must be true

| Assumption | If it fails |
|---|---|
| Users are independent | The most serious. Use one value per user, or a mixed model |
| Similar spread in each group | Use Welch's ANOVA |
| Averages roughly normal | Fine for moderate groups. Otherwise Kruskal-Wallis, on ranks |

With only two groups, ANOVA and the t-test give the same answer: $F = t^2$.

## Factorial designs: test two things at once

You want to test a new **layout** and a new **price** display. Make all four combinations.

| | Old price display | New price display |
|---|---|---|
| **Old layout** | 10.0% | 11.0% |
| **New layout** | 12.0% | 16.0% |

:::walk
1. **Main effect of layout**: average of the bottom row minus the top row: 14.0 − 10.5 = +3.5 points.
2. **Main effect of price display**: right minus left: 13.5 − 11.0 = +2.5 points.
3. **Interaction**: does the price display help *more* with the new layout? 4.0 with the new, 1.0 with the old. The difference is +3.0 points.
4. **Decision**: launch both. Together they give +6.0, more than the +3.0 you would expect from adding their separate effects (2.0 + 1.0).
:::

**Why is it cheaper?** Every user helps to answer both questions. With 4,000 users in four cells, the layout comparison uses all 4,000 (2,000 against 2,000), and so does the price comparison. Two separate tests of the same precision would need 8,000. And separate tests could never reveal the interaction.

:::warn Read the interaction first
If there is a strong interaction, a "main effect" is an average over situations that behave differently. "The new price display adds 2.5 points" is true for nobody here: it adds 1 or 4, depending on the layout.
:::

```python factorial.py
import numpy as np, pandas as pd, statsmodels.formula.api as smf
rng = np.random.default_rng(163); n = 40_000
d = pd.DataFrame({"layout": rng.integers(0, 2, n), "price": rng.integers(0, 2, n)})
p = np.array([[.10, .11], [.12, .16]])[d.layout, d.price]
d["bought"] = (rng.random(n) < p).astype(float)
m = smf.ols("bought ~ layout * price", d).fit(cov_type="HC3")
for k, name in {"layout": "layout, with OLD price display", "price": "price display, with OLD layout", "layout:price": "extra when both are new"}.items():
    lo, hi = m.conf_int().loc[k]
    print(f"{name:34} {m.params[k]*100:+.1f} points   95% {lo*100:+.1f} to {hi*100:+.1f}")
print("\nconversion by cell:\n", (d.groupby(["layout", "price"]).bought.mean() * 100).round(1).unstack().to_string())
```

Notice how wide the interaction's interval is. Interactions are harder to measure than main effects: for one of the same size you need about four times the users.

## Four tools that make an experiment sharper

### 1. Randomise

It protects you against causes you have not thought of. If you test design A in the morning and B in the evening, you are testing morning against evening too.

### 2. Block: compare like with like

If you know that something matters, do not leave it to luck. Split the users by it first, then randomise *inside* each group. "Block what you can, randomise what you cannot."

```text Example: fertiliser, or a new sales script
20 salespeople, very different in skill.
Unblocked:  10 random people get the script. By luck, the stronger ones may all be in one group.
Blocked:    rank by last year's sales, make 10 pairs, toss a coin inside each pair.
Each pair is a fair little contest. The difference in skill between pairs no longer adds noise.
```

### 3. Repeat

One measurement cannot tell a real difference from noise. But repeat the right thing: measuring one person ten times tells you about that person, not about people.

### 4. Use the same person twice, with care

In a **crossover** design each person tries both versions. Between-person noise disappears. The danger is **carry-over**: the first version affects how they react to the second. Randomise the order, and leave a gap.

## Random effects: groups that are a sample

Twenty call-centre agents handle calls under two scripts. You do not care about these twenty agents. They stand for all agents. Treat "agent" as a **random effect**: each has a personal level, drawn from a distribution, and the model estimates how much agents vary.

```text Splitting the variation
Between agents: variance 9      Within one agent, call to call: variance 27
ICC = 9 / (9 + 27) = 0.25       a quarter of the variation is WHO took the call
100 calls from 1 agent    tells you about that agent
100 calls from 20 agents  design effect 1 + (5 - 1) x 0.25 = 2, worth 50 independent calls
```

## Many factors, few runs

Seven settings with two levels each make 128 combinations. A **fractional factorial** runs a chosen half or quarter of them. You keep clean main effects and give up the ability to separate some interactions from each other. It suits screening: find the two or three settings that matter, then study those properly. For tuning continuous settings one after another, **Bayesian optimisation** is the modern relative.

:::say Say it in the interview: "why not just run several t-tests?"
"With five groups there are ten pairs, and at 5% each I'd have up to a 40% chance of at least one false alarm. ANOVA asks one question first: is there any difference at all? It compares variation between the groups with variation inside them. If the answer is yes, I follow with Tukey's test to find which pairs differ, with the error rate controlled. If I had planned one specific comparison in advance, such as each variant against control, I'd go directly to that, with Dunnett's correction."
:::

## Traps

- **Stopping at a significant F.** It does not say which group differs, or by how much.
- **One factor at a time.** You need more users and miss the interactions.
- **Counting repeated measurements as extra people.** This is called pseudo-replication.
- **Changing the design midway** because one cell looks good.

## Practice

:::qa [ANOVA and design|1] What does an F ratio near 1 mean?
The averages of the groups differ by about as much as you would expect from the noise inside the groups. There is no evidence that the groups differ.
:::

:::qa [ANOVA and design|2] In a 2 by 2 test, conversion is 5% (neither), 6% (A only), 7% (B only) and 6% (both). What do you launch?
B alone. Each change helps by itself, but together they interfere: the interaction is $6 - 6 - 7 + 5 = -2$ points. If you had tested them in two separate experiments, you would have launched both and lost a point against B alone.
:::

:::qa [ANOVA and design|2] You measure 3 patients 100 times each under a new treatment and 3 under the old one. What is your sample size?
Three per group, for a question about patients. The 100 measurements only make each patient's own average precise. Differences between patients are the main uncertainty, and only more patients reduce it.
:::

:::qa [ANOVA and design|3] How do you choose between blocking at the design stage and adjusting at the analysis stage?
They use the same information. Blocking guarantees balance, which matters with few units, such as stores or cities. With thousands of users, chance balances the groups well, and regression adjustment or CUPED gives nearly the same precision with a simpler set-up. If you block, include the blocks in the analysis, or you throw away the gain.
:::

:::keys Key takeaways
- F compares variation between groups with variation inside them.
- A significant F needs a follow-up: which pairs, and by how much.
- Factorial designs answer two questions with the same users and reveal interactions.
- Block what you know, randomise the rest, and repeat the right unit.
:::

## References

1. statsmodels. [ANOVA](https://www.statsmodels.org/stable/anova.html). One-way and factorial analysis in Python.
2. SciPy. [Tukey's HSD](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.tukey_hsd.html). All pairwise comparisons with the error rate controlled.
