eb: Statistics · 1 of 11
title: Sampling, bias and paradoxes
lead: Most wrong conclusions come from how the data was collected, not from the formula applied to it. This page covers describing data honestly, the ways a sample can mislead, missing data, and the three paradoxes interviewers love.
meta: Runnable: simpson.py
---
## The question behind this page

Your app's in-product survey shows 4.6 out of 5 satisfaction, from 200,000 responses. Your CEO wants to announce it. What do you say? A large sample does not help here. People who had already left the app never saw the survey.

## Describe data before you test it

| Measure | What it tells you | When it misleads |
|---|---|---|
| Mean | Total divided by count. The right one for revenue. | A few extreme values move it |
| Median | The middle value. The typical user. | Hides changes in the tail |
| Percentiles (p90, p99) | Experience of the worst-off | Noisy when few points lie beyond it |
| Standard deviation | Typical distance from the mean | Inflated by outliers |
| IQR, p75 − p25 | Spread of the middle half | Ignores the tails |
| Skewness | Which side the long tail is on | Hard to estimate from small samples |

```text Example: mean or median?
Ten salaries in ₹ lakh: 8, 9, 9, 10, 10, 11, 11, 12, 12, 108
Mean   = 200 / 10 = 20.0      nobody earns close to this
Median = (10 + 11) / 2 = 10.5
"What will payroll cost for 100 people like this?"  Use the mean.
"What does a typical employee earn?"                Use the median.
```

### Outliers

Do not delete a value because it is inconvenient. Ask what it is.

:::walk
1. **An error** (age 999, a duplicated event): fix or remove it, and write down the rule.
2. **A different population** (a bot, an internal test account): exclude the *population* with a rule that applies to everyone equally.
3. **Real but rare** (a ₹5 lakh order): keep it. Cap it for the test, report both, or use a robust method.
:::

In an A/B test, the rule must be set before looking at the results and applied the same way to both groups.

## Ways a sample can lie

:::flow Where bias enters, from the whole population down to your conclusion. Click each stage.
n a b 15 40 130 64 | Population | who you care about | All customers, including those who left, never signed up, or do not answer surveys.
n b a 165 40 130 64 | Reachable | coverage bias | Those your method can reach. An app survey misses web-only users and people who uninstalled.
n c a 315 40 130 64 | Responded | non-response | Those who answer. Very happy and very angry people reply more often.
n d r 465 40 130 64 | Still there | survivorship | Those who remain when you look. Churned users have gone from the active table.
n e t 615 40 130 64 | Analysed | your filters | Those who pass your joins and filters. An inner join silently drops people with no orders.
e a b
e b c
e c d
e d e
:::

- **Selection bias**: who gets into the data depends on the thing you are measuring. Reviews are written by people with strong opinions.
- **Survivorship bias**: you see only what survived. The classic story is Abraham Wald in the Second World War, who advised looking at where returning aircraft had *no* damage, because planes hit there did not return. Microsoft's experimentation team uses this example to explain missing users in A/B tests [[1]].
- **Length bias**: longer things are more likely to be caught when you look at one moment. A snapshot of open support tickets over-represents the slow ones.
- **Measurement bias**: the instrument is off, for example an event that fires twice on Android.

A bigger sample makes a biased estimate *more precisely wrong*. Error has two parts:

$$\text{MSE} = \text{bias}^2 + \text{variance}$$

Only the variance shrinks with $n$.

:::say Say it in the interview: the 4.6 survey
"I would not publish it as customer satisfaction. The respondents are current, engaged users who chose to answer. The people we most need to hear from have left. The large count makes the number precise but not representative. I would call it 'satisfaction among active users who responded', report the response rate, and check it by sending a short survey to a random sample that includes churned users, following up with those who do not reply."
:::

## Sampling designs

| Design | How | Good for | Watch out |
|---|---|---|---|
| Simple random | Everyone equally likely | The default | Small groups may be missed |
| Stratified | Random sample within each group | Guarantees each group, lowers variance | Weight back to true shares |
| Cluster | Pick whole groups (stores, cities) | Cheaper field work | Larger errors, since members are alike |
| Systematic | Every $k$-th item | Production lines, logs | Hidden cycles that match $k$ |

```text Example: why stratify a labelling budget
You want a fraud model's precision and recall from 1,000 hand labels. 0.5% of orders are fraud.
Simple random: about 5 fraud cases. Recall is unmeasurable.
Stratified:    500 from high scores, 500 from low scores.
               Then weight each label by (group size / number sampled) to undo the design.
```

## Missing data

Ask *why* it is missing, since that decides what is safe.

| Type | Meaning | Example | Safe approach |
|---|---|---|---|
| MCAR | Missing completely at random | A random 1% of logs lost | Dropping rows is unbiased, only wasteful |
| MAR | Depends on things you observe | Older devices send less data, and you know the device | Impute or weight using those variables |
| MNAR | Depends on the missing value itself | High earners skip the income question | No purely statistical fix. Model the cause or run a sensitivity analysis |

Filling in the mean shrinks the variance and weakens correlations. **Multiple imputation** fills the gaps several times with plausible random values, analyses each version, and combines them so the extra uncertainty is counted. For prediction, a "was missing" flag is often informative in itself.

## Three paradoxes

### Simpson's paradox: the trend reverses when you combine groups

The best-known real case is graduate admissions at Berkeley in 1973. Across the university about 44% of men and 35% of women were admitted. Department by department, most showed no significant bias against women, and a few admitted women at higher rates [[2]]. Women had applied more to departments that were hard for anyone to get into.

Here is the same pattern in product data.

```python simpson.py
data = {                    #  (buyers, visitors)
    "new users":       {"old page": (100, 2000), "new page": (480, 8000)},
    "returning users": {"old page": (1600, 8000), "new page": (420, 2000)},
}
tot = {"old page": [0, 0], "new page": [0, 0]}
for group, arms in data.items():
    for arm, (b, v) in arms.items():
        tot[arm][0] += b; tot[arm][1] += v
        print(f"{group:16} {arm}: {b / v:6.1%}")
for arm, (b, v) in tot.items():
    print(f"{'everyone':16} {arm}: {b / v:6.1%}")

# compare like with like: weight each group by its share of all visitors
share = {g: sum(v for _, v in arms.values()) / 20000 for g, arms in data.items()}
for arm in tot:
    print(f"{'adjusted':16} {arm}: {sum(share[g] * data[g][arm][0] / data[g][arm][1] for g in data):6.1%}")
```

The new page wins in both groups and loses overall, because it was shown mostly to new users, who buy less. The lurking variable, user type, affects both who sees the page and whether they buy.

**Which number should you believe?** It depends on cause, not on arithmetic. If the third variable comes *before* the treatment and affects both (user type), use the groups. If it is a *result* of the treatment (for example, "added to cart"), do not split by it, because you would remove part of the effect. Randomisation avoids the problem, since groups are then balanced on average.

### Berkson's paradox: selection creates a false correlation

```text Example: "our hires show no link between test score and interview score"
Among all applicants, test and interview scores are unrelated.
You hire when the SUM is high.
Among hires: a low test score implies a high interview score, or they would not be there.
So among hires the two look NEGATIVELY correlated.
Conclusion "the test is useless" is wrong. You are looking only at people it already filtered.
```

This is also called restriction of range. It appears whenever you analyse only admitted, approved, clicked or hospitalised cases.

### Regression to the mean

Extreme values are followed by more ordinary ones. It is explained with numbers on the [Joint distributions](#joint) page. Suspect it whenever a group was *chosen because* it was extreme.

## Worked by hand

### Describe one small dataset completely

Eleven delivery times in minutes, already sorted: 18, 20, 21, 22, 24, 25, 27, 28, 30, 34, 81.

:::walk
1. **Mean**: the sum is 330, so 330/11 = 30.0.
2. **Median**: the 6th of 11 values, 25.
3. **Quartiles**: the middle of the lower five values is 21. The middle of the upper five is 30.
4. **IQR** (the spread of the middle half): 30 − 21 = 9.
5. **Outlier rule**: anything above 30 + 1.5 × 9 = 43.5, or below 21 − 13.5 = 7.5. So 81 is flagged.
6. **Standard deviation**: 17.5 with the 81, and 4.9 without it.
:::

```text What to say about it
"A typical delivery takes 25 minutes, and half of them take between 21 and 30.
 One took 81 minutes and pulls the average up to 30. I would look into that one,
 and report the median with the 90th percentile."
```

### Standard deviation, slowly

Four numbers: 4, 6, 8, 10. The mean is 7.

| Value | Distance from 7 | Squared |
|---|---|---|
| 4 | −3 | 9 |
| 6 | −1 | 1 |
| 8 | 1 | 1 |
| 10 | 3 | 9 |

The squares add to 20. Divide by $n-1 = 3$ to get the variance, 6.67. The square root is 2.58. We square so that negative and positive distances do not cancel, and take the root at the end to get back to the original units.

### Correcting a sample that is out of balance

A survey has 80 answers from men and 20 from women. Your customers are half and half. Satisfaction is 70% among the men and 90% among the women.

```text Weight each group by its true share
As collected     (80 x 70% + 20 x 90%) / 100 = 74%
Corrected        0.5 x 70% + 0.5 x 90%       = 80%
Each man counts 50/80 = 0.625 of a person, and each woman 50/20 = 2.5.
```

The 20 women now carry half the answer, so the result is more uncertain than 100 balanced answers would be. The correction is also only as good as those 20 women are typical.

### Four stories, four names

| Story | Name | Question to ask |
|---|---|---|
| "Users who contacted support are less happy" | Selection | Who chooses to be in this group? |
| "All our successful startups dropped out of college" | Survivorship | Where are the failures? |
| "Worst stores improved after training" | Regression to the mean | What did the untrained worst stores do? |
| "Conversion fell overall but rose in every country" | Simpson's paradox | Did the mix change? |

## Going deeper

### Weighting back: inverse probability weights

If unit $i$ was sampled with probability $\pi_i$, count it as $1/\pi_i$ people. The estimate of a total is $\sum y_i/\pi_i$ (Horvitz-Thompson). It is unbiased for any design in which every unit had some chance of selection, and it cannot be repaired for units that had none.

```text Example: undo an oversample
You surveyed 500 enterprise customers (of 1,000) and 500 small ones (of 99,000).
Satisfied: 80% of enterprise, 60% of small.
Unweighted    (400 + 300)/1000 = 70%       describes nobody
Weighted      0.01 x 80% + 0.99 x 60% = 60.2%

The price of unequal weights: effective sample = (Σw)²/Σw²
Weights 2 and 198:  (1000 + 99000)² / (500 x 4 + 500 x 39204) = 10¹⁰/19,604,000 = 510
For the overall average, your 1,000 responses are worth 510.
```

### Allocating a sample between strata

To minimise the variance of the overall mean, sample each group in proportion to **size × standard deviation** (Neyman allocation), not size alone. If costs differ, divide by the square root of the cost. A group of tiny size and huge spread, such as the largest customers in a revenue estimate, deserves far more than its share. At the limit, take all of them.

### Raking: matching several margins at once

A survey may be off on age, gender *and* region, and you may know only each total, not their combinations. **Raking** adjusts the weights to match age, then gender, then region, and repeats until all fit. It assumes that within a cell, those who answered resemble those who did not. When non-response depends on the answer itself, as with political or satisfaction surveys, weighting can make the numbers look right and still be wrong.

### Simpson's paradox: the decision rule

:::walk
1. Draw the causal graph of treatment, outcome and the third variable.
2. If the third variable is a **common cause**, adjust: use the within-group numbers, averaged over the population's mix.
3. If it lies **between** treatment and outcome, do not adjust for the total effect.
4. If it is a **consequence** of both, never adjust.
:::

```text Example: identical tables, opposite answers
                          Drug       No drug
Group 1                   81/87      234/270      93% vs 87%
Group 2                  192/263      55/80       73% vs 69%
Overall                  273/350     289/350      78% vs 83%

If the third variable is SEX (fixed before treatment): the drug helps. Use the rows.
If it is BLOOD PRESSURE AFTER treatment, and the drug works partly by changing it:
the overall row is the total effect, and the drug harms.
The arithmetic is the same. Only the story tells you which to use.
```

### Big data does not rescue a biased sample

The error of a sample mean can be written as (data defect correlation) × (difficulty of the problem) × $\sqrt{(N-n)/n}$, a decomposition due to Xiao-Li Meng. If being in the data is even slightly correlated with the outcome, the effective sample size collapses.

```text Example: how small a correlation ruins a huge sample
Population N = 100 million. You have data on n = 10 million (10%).
Correlation between "is in the data" and the outcome: 0.01
Effective size = n/(N - n) x 1/ρ² = 0.111 x 10,000 = 1,111
Ten million self-selected records are worth about 1,100 random ones.
```

## Traps

- **"We have the full population, so no uncertainty."** You usually want to say something about next month's users, so this month is still a sample.
- **Averaging percentiles.** The p99 of the day is not the average of 24 hourly p99s. Merge histograms or sketches instead.
- **Rows as people.** 1 million events from 10,000 users is a sample of 10,000.
- **Splitting until something reverses.** Simpson's paradox is a reason to think about cause, not to slice at will.

## Practice

:::qa [Sampling|1] A streaming app reports that users who enable downloads watch 40% more. Should it push downloads?
Not on this evidence. Heavy watchers and travellers choose downloads, so the direction may run from engagement to downloads. I would run a randomised prompt, and compare all prompted users with all unprompted ones, whether or not they enabled downloads.
:::

:::qa [Sampling|2] Average delivery time improved in every city, yet the national average got worse. How?
The mix shifted: more orders now come from slow cities. Report the change in two parts. Rate effect: each city's change at the old mix. Mix effect: the change in shares at the old speeds. Growth into harder areas is not a failure of operations.
:::

:::qa [Sampling|2] You want the average number of children per family and you ask students at a school. What is wrong?
Families with more children are more likely to be sampled (a family with 4 children has up to 4 chances), and families with none are never sampled. Weight each answer by $1/\text{children}$ to correct the first. Nothing in the data corrects the second.
:::

:::qa [Sampling|2] A dashboard has 15% missing values for household income. What do you do?
First find out why: compare rows with and without income on everything else you know. If missingness relates to observed variables, use multiple imputation or weighting. If people hide high incomes, no method can recover that from the data alone, so I would show how results change under different assumptions. I would add a missing flag for prediction, and never silently fill the mean.
:::

:::qa [Sampling|3] How would you estimate how many fish are in a lake? Or how many distinct bugs are in a codebase?
Capture and recapture. Mark 100 fish and release them. Catch 80 later and find 16 marked. The marked share is 20%, so the estimate is $100 \times 80 / 16 = 500$. For bugs: reviewer A finds 20, reviewer B finds 15, and 10 are common, so the estimate is $20 \times 15/10 = 30$. It assumes independent catches. If some bugs are easy for everyone, the overlap is too high and the true total is higher than the estimate.
:::

:::keys Key takeaways
- Ask who is missing before asking what the average is.
- More data reduces variance, never bias.
- For Simpson's paradox, use the causal story to decide whether to split.
- Conditioning on a selected group can invent a correlation.
:::

## References

1. Microsoft Experimentation Platform. [Diagnosing sample ratio mismatch in A/B testing](https://www.microsoft.com/en-us/research/articles/diagnosing-sample-ratio-mismatch-in-a-b-testing/). Opens with Wald and the missing planes, then applies the idea to missing users.
2. Dong, Cai and Zhao. [Simpson's paradox beyond confounding](https://philsci-archive.pitt.edu/23815/1/Dong_Cai_Zhao_SP%20beyond%20confounding.pdf). Summarises the 1973 figures from Bickel, Hammel and O'Connell, "Sex bias in graduate admissions", Science 187 (1975).
