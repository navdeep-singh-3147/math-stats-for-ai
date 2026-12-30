eb: Statistics · 5 of 11
title: Choosing the right test
lead: Given a situation, name the test, its assumptions, and what you would do if they fail. One decision flow, one table, and a worked example for each test that interviews ask about.
meta: Runnable: tests_tour.py
---
## The question behind this page

"You have two groups and want to know if they differ. What test?" is a trap if you answer straight away. The interviewer wants three questions back: what type is the metric, are the groups independent or paired, and what is the independent unit?

:::flow From the data to the test. Click a box for when to use it.
n q bx 15 125 120 60 | Outcome | what type? | A number (revenue, time), a yes/no, a category, or time until an event.
n a b 185 15 150 54 | Number | 2 groups | Average order value, latency, score.
n b b 185 85 150 54 | Number | 3+ groups | Several variants at once.
n c a 185 155 150 54 | Yes/no, category | counts | Conversion, plan chosen.
n d r 185 225 150 54 | Time to event | censoring | Churn, conversion delay, with some users not finished yet.
n e t 400 8 345 32 | Independent: Welch's t-test | | The default for two means. Does not assume equal variances, so prefer it over the classic Student version.
n f t 400 44 345 32 | Paired: paired t-test | | Same user before and after, or same test question for two models.
n g t 400 80 345 32 | ANOVA, then Tukey's test | | Is any group different? Then which ones, with correction for many comparisons.
n h t 400 116 345 32 | Skewed ranks: Mann-Whitney, Kruskal | | Compare ranks instead of means when outliers dominate. Answers a different question.
n i t 400 152 345 32 | Large counts: z-test or chi-square | | For a 2x2 table the two are the same test: chi-square = z squared.
n j t 400 188 345 32 | Small counts: Fisher's exact | | When an expected cell count is below 5.
n k t 400 224 345 32 | Paired yes/no: McNemar | | The same items judged under both conditions.
n l t 400 260 345 32 | Log-rank test, Cox model | | Compares survival curves, using incomplete cases correctly.
e q a
e q b
e q c
e q d
e a e
e a f
e b g
e b h
e c i
e c j
e c k
e d l
:::

## The table to remember

| Test | Question | Assumes | If it fails |
|---|---|---|---|
| Welch's t | Do two means differ? | Independent units, mean roughly normal | Bootstrap or permutation |
| Paired t | Is the mean difference zero? | Differences independent | Wilcoxon signed-rank |
| ANOVA | Do any of several means differ? | Independent, similar variances | Welch's ANOVA |
| Mann-Whitney U | Does one group tend to have larger values? | Independent | Permutation test |
| Chi-square | Are two categories related? | Expected counts of 5 or more | Fisher's exact, simulation |
| McNemar | Did paired yes/no answers shift? | Pairs independent | Exact binomial on the changed pairs |
| Kolmogorov-Smirnov | Do two distributions differ anywhere? | Continuous, independent | Weak in the tails; Anderson-Darling |
| Pearson correlation | Is there a straight-line relation? | No wild outliers | Spearman (ranks) |
| Permutation | Any statistic: is it surprising under no difference? | Labels exchangeable | – |

## Each test on real-looking data

```python tests_tour.py
import numpy as np
from scipy import stats
from statsmodels.stats.contingency_tables import mcnemar
rng = np.random.default_rng(12)
p = lambda x: "p < 0.0001" if x < 1e-4 else f"p = {x:.4f}"

# 1. Paired data: the same 40 stores before and after a layout change
base = rng.normal(100, 25, 40); before = base + rng.normal(0, 4, 40); after = base + 3 + rng.normal(0, 4, 40)
print("Layout change, unpaired Welch t :", p(stats.ttest_ind(after, before, equal_var=False).pvalue))
print("Layout change, paired t         :", p(stats.ttest_rel(after, before).pvalue))

# 2. Chi-square: does plan choice depend on channel?
table = np.array([[120, 60, 20], [90, 80, 30]])               # rows: ads, referral. columns: free, pro, team
chi2, pv, dof, exp = stats.chi2_contingency(table)
print(f"Plan by channel, chi-square     : chi2 = {chi2:.2f}, dof = {dof}, {p(pv)}")
print("   expected under independence  :", np.round(exp[0], 1))

# 3. Fisher: a rare side effect, 1/50 vs 7/50
print("Rare event, Fisher's exact      :", p(stats.fisher_exact([[1, 49], [7, 43]])[1]))

# 4. McNemar: two models on the same 500 questions
#            B right  B wrong
both = [[340,     25],      # A right
        [ 48,     87]]      # A wrong
print("Model A 73.0% vs B 77.6%, McNemar:", p(mcnemar(both, exact=True).pvalue))
print("   same totals, wrongly unpaired :", p(stats.chi2_contingency([[365, 135], [388, 112]], correction=False)[1]))

# 5. ANOVA: three variants
g = [rng.normal(m, 10, 80) for m in (50, 50, 55)]
print("Three variants, ANOVA           :", p(stats.f_oneway(*g).pvalue))
print("   which pairs differ (Tukey)    :", [f"{i}-{j}" for i in range(3) for j in range(i) if stats.tukey_hsd(*g).pvalue[i, j] < .05])

# 6. Permutation test for the 90th percentile of latency
a, b = rng.lognormal(5, .6, 400), rng.lognormal(5, .75, 400)
obs = np.percentile(b, 90) - np.percentile(a, 90); allv = np.r_[a, b]
null = []
for _ in range(4000):
    s = rng.permutation(allv); null.append(np.percentile(s[400:], 90) - np.percentile(s[:400], 90))
print(f"p90 latency, permutation        : B - A = {obs:.0f} ms, {p((1 + np.sum(np.abs(null) >= abs(obs))) / 4001)}")
```

Two results to notice.

**Pairing (1 and 4).** The stores differ a lot from each other, which hides a small change. Comparing each store with itself removes that noise. For the two models, only the 73 questions where they *disagree* carry information: 48 against 25. McNemar is a coin-flip test on those.

**Permutation (6).** No formula was needed for a percentile. If the version label did not matter, shuffling labels would often give a gap this large. Count how often it does.

### Chi-square by hand

$$\chi^2 = \sum \frac{(\text{observed} - \text{expected})^2}{\text{expected}} \qquad \text{expected} = \frac{\text{row total} \times \text{column total}}{\text{grand total}}$$

```text Example: is this die fair? 60 rolls: 5, 8, 9, 8, 10, 20
Expected 10 each.
(25 + 4 + 1 + 4 + 0 + 100) / 10 = 13.4
Degrees of freedom = 6 - 1 = 5.   Critical value at 5% = 11.07
13.4 > 11.07, so reject fairness (p ≈ 0.02). The sixes drive it.
```

Degrees of freedom for a table are (rows − 1)(columns − 1): how many cells you can fill freely once the totals are fixed.

## Mann-Whitney is not "a t-test for skewed data"

It tests whether a random value from B tends to exceed a random value from A. It is not a test of means, nor strictly of medians. For revenue the business cares about the **mean**, because the mean times users is money. A variant can win on ranks and lose money by dropping a few big orders. For revenue with large $n$, use Welch's t-test on the mean, perhaps with capped values. For satisfaction scores or latencies, where the typical experience matters, ranks or percentiles make sense.

:::say Say it in the interview: "t-test or z-test?"
"They ask the same question. The z-test assumes we know the true standard deviation; the t-test accounts for estimating it from the data, so its tails are heavier. For small samples that matters. With thousands of users they give the same answer, so I'd use Welch's t-test by default. For conversion rates I'd use the two-proportion z-test, because there the variance follows from the rate itself."
:::

## Worked by hand

### Ten situations, ten answers

| Situation | Test | Why |
|---|---|---|
| Average order value, two groups of users | Welch's t | A number, two separate groups |
| Same users' spend, before and after | Paired t | Each user is compared with themselves |
| Click rate, two versions | Two-proportion z | Yes/no, large counts |
| Crash rate, 1 of 40 against 6 of 40 | Fisher's exact | Yes/no, tiny counts |
| Plan chosen (3 kinds) by country (4) | Chi-square | Two categories |
| Average rating in 5 cities | ANOVA | More than two groups |
| Two models, same 300 questions, right or wrong | McNemar | Paired yes/no |
| Satisfaction 1 to 5, two groups | Mann-Whitney | Ordered scores, not true numbers |
| Time until churn, two plans | Log-rank | Some users have not churned yet |
| p95 latency, two versions | Bootstrap or permutation | No simple formula |

### Paired t-test by hand

Using the five page-load drops from the [Intervals](#intervals) page: mean 40 ms, standard error 7.07.

$t = 40/7.07 = 5.66$ with 4 degrees of freedom, so $p = 0.005$. A clear improvement, from five users, because each was their own control.

### Chi-square by hand

**Does the plan chosen depend on the channel?**

| | Free | Paid | Total |
|---|---|---|---|
| **Ads** | 70 | 30 | 100 |
| **Referral** | 50 | 50 | 100 |
| **Total** | 120 | 80 | 200 |

:::walk
1. **What would we expect if channel did not matter?** Row total × column total ÷ everyone. Ads and Free: 100 × 120/200 = 60. In the same way: 40, 60, 40.
2. **Compare each cell**: (70−60)²/60 = 1.67, (30−40)²/40 = 2.5, (50−60)²/60 = 1.67, (50−40)²/40 = 2.5.
3. **Add**: 8.33.
4. **Degrees of freedom**: (2−1)(2−1) = 1. The 5% cut-off is 3.84.
5. **Conclude**: 8.33 is well above, $p = 0.004$. Channel and plan are related: referred users pay more often.
:::

### Mann-Whitney by hand

Ratings from group A: 3, 4, 6. From group B: 5, 7, 8. Do B's ratings tend to be higher?

```text Compare every A with every B
B = 5 beats 3 and 4             2 wins
B = 7 beats 3, 4 and 6          3 wins
B = 8 beats 3, 4 and 6          3 wins
Wins for B: 8 of 9 pairs = 89%

By luck alone, how often would 8 or 9 wins occur, for either side?  4 of the 20 arrangements: p = 0.20
```

The *effect* looks strong and the *evidence* is weak. Three against three is too few. Report both numbers.

### When two tests disagree

A t-test gives $p = 0.30$ and Mann-Whitney gives $p = 0.01$ on revenue per user. Which one is right? Both are. They answer different questions. The typical user spends more (ranks), but the average is not clearly higher, because a few large orders make it noisy. If the decision is about money, the mean is what matters. Look at what those few large orders are doing.

## Going deeper

### Nearly every test is a regression

Seeing this replaces a list to memorise with one idea.

| Test | Equivalent model | The test is on |
|---|---|---|
| One-sample t | $y = \beta_0$ | $\beta_0 = 0$ |
| Two-sample t | $y = \beta_0 + \beta_1\,\text{group}$ | $\beta_1 = 0$ |
| Paired t | $(y_2 - y_1) = \beta_0$ | $\beta_0 = 0$ |
| ANOVA | $y = \beta_0 + \beta_1 g_1 + \beta_2 g_2$ | all $\beta = 0$ (F test) |
| Correlation | $y = \beta_0 + \beta_1 x$, standardised | $\beta_1 = 0$ |
| Mann-Whitney | the same, on $\text{rank}(y)$ | $\beta_1 = 0$, approximately |
| Chi-square | Poisson regression on counts | the interaction |

The benefit is practical. As a regression, you can add covariates, cluster errors, or test whether the effect differs between groups, none of which the named tests allow.

### Why Welch and not Student

The equal-variance t-test breaks when variances *and* sizes differ. If the small group has the larger variance, false alarms rise well above 5%. If the large group does, power is lost. Welch loses almost nothing when variances are equal, so there is little reason to choose otherwise. Testing for equal variances first and then picking the test is worse than always using Welch.

```python welch.py
import numpy as np
from scipy import stats
rng = np.random.default_rng(89); reps = 20_000
def rate(n1, s1, n2, s2, eq):
    a, b = rng.normal(0, s1, (reps, n1)), rng.normal(0, s2, (reps, n2))
    return np.mean(stats.ttest_ind(a, b, axis=1, equal_var=eq).pvalue < .05)
print("false alarm rate, target 5%             Student   Welch")
for label, args in {"equal sizes, equal spread": (50, 1, 50, 1), "small group has 3x the spread": (15, 3, 100, 1),
                    "large group has 3x the spread": (15, 1, 100, 3)}.items():
    print(f"{label:38}{rate(*args, True):8.1%}{rate(*args, False):8.1%}")
```

### Mann-Whitney and AUC are the same number

$U/(n_1 n_2)$ is the share of pairs in which a value from group 1 exceeds one from group 2. That is the AUC of using the value to classify the group. So "AUC = 0.62" and "a random treated user beats a random control user 62% of the time" say the same thing, and a test of AUC = 0.5 is a Mann-Whitney test.

### Degrees of freedom, understood

Think of data as an arrow in $n$-dimensional space. Fitting a mean fixes its component in one direction. The residuals live in the remaining $n-1$ dimensions. Under normality, the squared length of the residual part is chi-square with that many degrees of freedom, and it is independent of the fitted part. Those two facts are all the t-test needs. In a table with fixed margins, $(r-1)(c-1)$ counts the free dimensions in the same way.

### Effect sizes to report beside the p-value

| Situation | Effect size | Rough reading |
|---|---|---|
| Two means | Cohen's $d = (\bar x_1-\bar x_2)/s$ | 0.2 small, 0.5 medium, 0.8 large |
| Two proportions | Difference, relative risk, odds ratio | Give the difference first |
| Association in a table | Cramér's $V$ | 0 to 1 |
| Ranks | $U/(n_1n_2)$ | 0.5 means none |
| ANOVA | $\eta^2$, share of variance explained | Like $R^2$ |

```text Example: relative risk hides the scale
Drug A cuts risk from 2 in 1,000 to 1 in 1,000.   Relative reduction 50%.
Absolute reduction 0.1 points. Number needed to treat = 1/0.001 = 1,000 people for one to benefit.
A headline says "halves the risk". Both are true. Report both.
```

## Traps

- **Checking normality of raw data and switching test because it fails.** The mean is what must be roughly normal.
- **Using 30 t-tests instead of ANOVA**, or running ANOVA and stopping without finding which groups differ.
- **Chi-square on percentages.** It needs raw counts.
- **Treating repeated measures as independent.** This is the costliest error on the list.
- **KS test with huge samples.** It flags differences nobody would care about. For drift, report a distance such as PSI and its size.

## Practice

:::qa [Choosing tests|1] You survey the same 200 customers before and after a redesign, on a 1 to 10 scale. Which test?
Paired, because the same people answer twice: a paired t-test on the differences, or Wilcoxon signed-rank if you prefer ranks. Then point out the larger issue: there is no control group, so any change over time is mixed in, and those who answered twice may not be typical.
:::

:::qa [Choosing tests|2] When would a chi-square test and a two-proportion z-test disagree?
For a 2 by 2 table without continuity correction, they do not: $\chi^2 = z^2$ and the p-values are identical. The z-test also gives a direction and an interval, while chi-square extends to more categories.
:::

:::qa [Choosing tests|2] Your metric is average clicks per session, and users have many sessions. Randomised by user. Which test?
Not a t-test on sessions, because sessions from one user are correlated. Either compute one number per user and test those, which changes the metric's meaning a little, or keep the ratio (total clicks over total sessions) and get its variance with the delta method or a user-level bootstrap.
:::

:::qa [Choosing tests|3] What exactly does a permutation test assume?
Exchangeability: under the null, any shuffling of labels is equally likely. Random assignment guarantees that. Its null is strong: the *whole distribution* is identical in both groups. If the means are equal but the variances differ and group sizes are unequal, a permutation test on the raw difference in means can reject too often. Permuting a studentised statistic fixes this for large samples.
:::

:::keys Key takeaways
- Ask first: type of metric, paired or not, independent unit.
- Welch by default for means; z-test or chi-square for counts; McNemar for paired yes/no.
- Pairing removes between-subject noise and can turn a hopeless test into a clear one.
- When there is no formula, permute or bootstrap.
:::

## References

1. SciPy. [Statistical functions](https://docs.scipy.org/doc/scipy/reference/stats.html). Documentation for the tests used in the code above.
2. statsmodels. [Contingency tables](https://www.statsmodels.org/stable/contingency_tables.html). McNemar's test and related methods.
