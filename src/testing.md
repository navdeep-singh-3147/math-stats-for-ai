eb: Statistics · 4 of 11
title: Hypothesis testing and power
lead: The most examined topic in data science interviews. What a p-value is and is not, the two ways to be wrong, how to size a test, and what happens when you run twenty of them.
meta: Runnable: multiple.py | 1 simulator
---
## The question behind this page

You test a new checkout button. The p-value is 0.04. Your manager says "so there's a 96% chance it works". If only one idea in ten at your company truly works, the chance is closer to 78%, and lower still if the test was small. This page shows why, and how to say it politely.

## The logic: a trial, not a proof

:::walk
1. **Null hypothesis, $H_0$**: the dull explanation. "The button changes nothing." We assume it, as a court assumes innocence.
2. **Alternative, $H_1$**: what we would conclude instead. "It changes conversion."
3. **Test statistic**: one number for how far the data is from what $H_0$ predicts, usually (estimate − expected) / standard error.
4. **p-value**: if $H_0$ were true, how often would we see a statistic at least this extreme?
5. **Decision**: if the p-value is below a level $\alpha$ fixed in advance (often 0.05), reject $H_0$.
:::

```text Example: a two-proportion z-test by hand
Control: 500 of 10,000 buy (5.0%).   Treatment: 570 of 10,000 buy (5.7%).

Pooled rate     (500 + 570) / 20,000                   = 0.0535     used because H0 says they are equal
Standard error  sqrt(0.0535 x 0.9465 x (2/10,000))     = 0.00318
z               (0.057 - 0.050) / 0.00318              = 2.20
p-value         2 x P(Z > 2.20)                        = 0.028
Interval        0.70 points ± 1.96 x 0.00318           = +0.08 to +1.32 points

Report: "Conversion rose 0.7 points (95% interval 0.1 to 1.3, p = 0.03).
The low end is small, so check that a 0.1 point gain would still pay for the change."
```

## What a p-value is not

The American Statistical Association published six principles in 2016 because misuse was so common. Two of them say that p-values do not measure the probability that the hypothesis is true, nor the size or importance of an effect [[1]].

| Wrong statement | Why it is wrong |
|---|---|
| "p = 0.03 means a 3% chance the null is true" | It is $P(\text{data} \mid H_0)$, not $P(H_0 \mid \text{data})$ |
| "p = 0.20 means there is no effect" | It means we could not tell. The test may be too small |
| "p = 0.001 means a big effect" | With millions of users, a trivial effect gets a tiny p-value |
| "p = 0.04 will replicate 96% of the time" | A repeat has roughly a 50% chance of p < 0.05 if the true effect equals the one observed |

### From p-value to "is it real?"

You need the base rate of good ideas, as in any [Bayes](#conditional) problem.

```text Example: 1,000 ideas tested, 10% truly work, power 80%, α = 5% two-sided
Works:      100 ideas  x 80%   =  80 significant
Does not:   900 ideas  x  5%   =  45 significant   (about half of these look like wins)

Among all significant results        45 / 125      = 36% are false
Among significant WINS only          22.5 / 102.5  = 22% are false
```

Kohavi and colleagues did this calculation with real success rates. For organisations where about 10% of experiments succeed, such as Booking.com, Google Ads and Netflix, they put the share of false positives among significant wins at 22% [[2]]. The lesson: surprising wins need stronger evidence, and a replication.

## Two ways to be wrong

| | $H_0$ true (no effect) | $H_0$ false (real effect) |
|---|---|---|
| **Reject** | Type I error, probability $\alpha$: false alarm | Correct, probability $1-\beta$: **power** |
| **Do not reject** | Correct | Type II error, probability $\beta$: a miss |

"Which is worse?" is a favourite follow-up, and the answer depends on the product. For a change to payment code, a false "it's fine" can cost a great deal. For a cheap, reversible copy change, missing real gains may cost more than an occasional dud. Set $\alpha$ and power from those costs, not from habit.

## Power and sample size

**Power** is the chance of detecting an effect that is really there. It rises with effect size, sample size and $\alpha$, and falls with noise.

:::sim powerSim | Simulator · Power | two curves and a threshold
:::

For two groups of $n$ each, 5% two-sided and 80% power:

$$n \approx \frac{2(1.96 + 0.84)^2\sigma^2}{\delta^2} \approx \frac{16\,\sigma^2}{\delta^2}$$

Here $\delta$ is the smallest effect worth detecting, the **minimum detectable effect** (MDE). Memorise the 16.

```text Example: sizing a test aloud
Baseline conversion 5%. We care about a relative lift of 5%, so δ = 0.0025.
σ² = 0.05 x 0.95 = 0.0475
n = 16 x 0.0475 / 0.0025² = 121,600 per group

At 20,000 eligible users a day, 10,000 per group: about 12 days. Run 14 to cover two full weeks.
Want to detect a 2.5% lift instead?  Four times as many: about 486,000 per group.
```

:::warn Underpowered tests exaggerate
If power is low, the only results that pass the threshold are lucky ones. At 10% power, a significant estimate is on average several times the true effect. This is the **winner's curse**. Never compute "observed power" after the test from the observed effect. It is only the p-value in another form and adds nothing.
:::

## One-sided or two-sided?

Two-sided asks "is it different?" and is the default. One-sided asks "is it better?" and needs about 20% fewer users for the same power. Use it only if you would act identically on "no change" and "worse", and decide before looking. Switching to one-sided after seeing $p = 0.08$ is cheating.

## Many tests at once

If you run 20 independent tests with no real effects, the chance of at least one false alarm is $1 - 0.95^{20} = 64\%$.

| Method | Controls | Rule | Use when |
|---|---|---|---|
| Bonferroni | Chance of *any* false alarm | reject if $p < \alpha/m$ | Few tests, costly mistakes |
| Holm | Same, more powerful | Sort; compare the $k$-th smallest to $\alpha/(m-k+1)$ | Always better than Bonferroni |
| Benjamini-Hochberg | Expected *share* of false discoveries (FDR) | Sort; largest $k$ with $p_{(k)} \le \frac{k}{m}q$, reject all up to it | Many metrics, screening features |

```python multiple.py
import numpy as np
from scipy import stats
from statsmodels.stats.multitest import multipletests
rng = np.random.default_rng(4)

m, real, reps = 100, 15, 2000                      # 100 metrics, 15 truly change
out = {k: [0, 0, 0] for k in ("none", "bonferroni", "holm", "fdr_bh")}
for _ in range(reps):
    z = rng.normal(size=m); z[:real] += 3.0         # true effects are 3 standard errors
    p = 2 * stats.norm.sf(abs(z))
    for k in out:
        rej = p < .05 if k == "none" else multipletests(p, .05, method=k)[0]
        false = rej[real:].sum()
        out[k][0] += false > 0; out[k][1] += false / max(1, rej.sum()); out[k][2] += rej[:real].sum()
print(f"{'method':12}{'any false alarm':>17}{'false share':>13}{'real ones found':>17}")
for k, (a, b, c) in out.items():
    print(f"{k:12}{a/reps:17.0%}{b/reps:13.1%}{c/reps:12.1f} of {real}")
```

Read the last two columns together. With no correction you find the most real changes, but about a quarter of your list is false. Benjamini-Hochberg keeps that share under 5% and finds clearly more than Bonferroni.

In practice, choose **one primary metric** in advance, tested at full $\alpha$. Correct across the secondary metrics, and treat slices as ideas for the next test.

## Proving "no difference"

A large p-value does not show that two things are equal. To show it, choose a margin and test against that.

- **Non-inferiority**: "the cheaper model is at most 1 point worse". Accept if the lower end of the interval for (new − old) is above −1.
- **Equivalence** (TOST): the whole interval lies inside ±1.

```text Example: replacing an expensive model with a cheap one
Difference in pass rate (cheap - expensive): -0.3 points, 95% interval -0.9 to +0.3
Margin agreed beforehand: 1 point.
The interval stays above -1, so non-inferior. Switch and save the cost.
```

:::say Say it in the interview: "p = 0.06. What do you do?"
"I would not flip from yes to no at 0.05. First I look at the interval: if it runs from −0.1% to +4%, the data leans positive but cannot rule out nothing. Then the decision: how costly is shipping a dud, and how costly is waiting? If the change is cheap and reversible, and guardrails are fine, shipping can be reasonable, and I would say openly that it is a judgement call. If it matters, I would run a new, larger test sized for this effect. What I would not do is extend this same test until it crosses 0.05, because that inflates false positives."
:::

## Worked by hand

### A complete test in seven lines

**A machine should fill 500 ml. Nine bottles average 497 ml with standard deviation 4 ml. Is it off?**

```text Solution
1 Null            the true mean is 500
2 Alternative     it is not 500 (either way, so two-sided)
3 Level           5%, chosen before measuring
4 Standard error  4 / sqrt(9) = 1.33
5 Statistic       t = (497 - 500) / 1.33 = -2.25,  with 8 degrees of freedom
6 p-value         0.055      (critical value 2.306, and 2.25 falls just short)
7 Conclusion      Not enough evidence at 5%. The interval is 493.9 to 500.1 ml.
```

Now the judgement. Nine bottles is a tiny test, and the interval is nearly all below 500. The right action is to measure more bottles, not to declare the machine fine.

### Find a p-value without any formula

A p-value answers "how often would luck alone do this?" You can simply try luck.

Six new pages scored 7, 8, 9 and old pages 4, 5, 6. The difference in averages is 3. Is it luck?

:::walk
1. If the label "new" means nothing, any three of the six scores could have been the "new" ones.
2. There are $\binom63 = 20$ ways to choose three.
3. Only one of them, {7, 8, 9}, gives a difference of +3. One, {4, 5, 6}, gives −3.
4. So a gap this large, in either direction, happens in 2 of 20 cases: $p = 0.10$.
:::

Even a perfect separation of three against three cannot be significant at 5%. There is not enough data for luck to be ruled out.

### Errors and power through a smoke alarm

| | No fire | Fire |
|---|---|---|
| **Alarm rings** | Type I error: burnt toast | Correct: this is power |
| **Silent** | Correct | Type II error: the dangerous one |

Make the alarm more sensitive, and you catch more fires (more power) with more burnt toast (higher $\alpha$). The only way to improve both is a better sensor, which in statistics means **more data or less noise**.

### Power calculated by hand

**True conversion lift is 1 point, from 10% to 11%. You test 5,000 users per group. What is your chance of finding it?**

```text Solution
Standard error   sqrt(0.10 x 0.90/5000 + 0.11 x 0.89/5000)   = 0.00613
Expected z       0.01 / 0.00613                              = 1.63
You need z above 1.96.
Power            P(Z > 1.96 - 1.63) = P(Z > 0.33)            = 37%
```

You would miss a real improvement nearly two times out of three. With 14,700 per group, the expected z is 2.8 and power is 80%. This is why you size the test *before* running it.

## Going deeper

### Deriving the sample size formula

:::walk
1. The estimated difference has standard error $SE = \sqrt{2\sigma^2/n}$.
2. To reject at 5%, the estimate must exceed $1.96\,SE$.
3. If the true effect is $\delta$, the estimate is centred at $\delta$. For 80% of estimates to exceed the line, the line must sit $0.84\,SE$ below the centre.
4. So $\delta = (1.96 + 0.84)\,SE = 2.8\,SE$.
5. Square and solve: $n = 2 \times 2.8^2\,\sigma^2/\delta^2 = 15.7\,\sigma^2/\delta^2$.
:::

Step 4 is the one to remember. A test with 80% power can find effects about 2.8 standard errors in size. If you know the standard error your platform usually gets, you know its MDE at once. With an unequal split, $n_{total}$ grows by $\frac{1}{4r(1-r)}$, where $r$ is the treatment share: 10/90 needs 2.8 times the users of 50/50.

### How badly do small tests exaggerate?

```python type_m.py
import numpy as np
from scipy import stats
rng = np.random.default_rng(83)
print("power   significant estimates overstate by   wrong sign")
for power in (0.80, 0.50, 0.20, 0.08):
    lo, hi = 0.0, 5.0                                         # find the true effect, in SEs, that gives this power
    for _ in range(50):
        d = (lo + hi) / 2
        lo, hi = (d, hi) if stats.norm.sf(1.96 - d) + stats.norm.cdf(-1.96 - d) < power else (lo, d)
    z = rng.normal(d, 1, 2_000_000); sig = z[abs(z) > 1.96]
    print(f"{power:4.0%} {np.mean(abs(sig)) / d:20.1f} x {np.mean(sig < 0):26.1%}")
```

These are called **Type M** (magnitude) and **Type S** (sign) errors. At 8% power, a significant result is several times too large, and points the *wrong way* a noticeable share of the time. "It was significant even with a small sample, so it must be strong" is exactly backwards.

### How Benjamini-Hochberg works on real numbers

```text Example: 8 metrics, target false discovery rate 5%
Rank k    p-value     k/8 x 0.05      p below the line?
  1       0.001        0.00625         yes
  2       0.008        0.01250         yes
  3       0.017        0.01875         yes
  4       0.024        0.02500         yes   <- the LAST yes
  5       0.041        0.03125         no
  6       0.060        0.03750         no
  7       0.210        0.04375         no
  8       0.740        0.05000         no
Reject ranks 1 to 4. Everything up to the last yes counts, even if an earlier one had failed.
Bonferroni (0.05/8 = 0.00625) rejects only the first. Holm also stops after the first.
```

Why it controls the share: if $m_0$ metrics are truly null, about $m_0 t$ of them fall below a threshold $t$. If $R$ are rejected in total, the false share is about $m_0t/R \le mt/R$. BH picks the largest $t$ that keeps this estimate under 5%. It is valid when tests are independent or positively related. For arbitrary dependence, use Benjamini-Yekutieli.

### Choosing alpha from costs

```text Example: launch decision as expected value
Prior chance the idea works: 20%.  If it works: +₹50 lakh.  If it does not: -₹10 lakh (upkeep, clutter).
Compare rules, with power computed for the same sample size:

α (one-sided)    Power     Gain = 0.2 x power x 50 - 0.8 x α x 10
  1%             0.60        6.00 - 0.08 = 5.92
  5%             0.82        8.20 - 0.40 = 7.80
 15%             0.94        9.40 - 1.20 = 8.20      best of these
 30%             0.98        9.80 - 2.40 = 7.40
```

When false launches are cheap and wins are large, a looser threshold is right. When a false launch is expensive, the same calculation points to 1%. The 5% convention is a default for people who have not done this sum.

### Multiple looks and multiple metrics are the same problem

Each look at the data, each metric, each segment and each way of handling outliers is another chance for noise. With many reasonable choices, a researcher can reach $p < 0.05$ without ever consciously cheating. This is the **garden of forking paths**. The remedy is to write down the primary analysis before looking at the outcome.

## Traps

- **Peeking**: checking daily and stopping at the first $p < 0.05$. See [A/B testing](#ab-testing).
- **Statistical is not practical.** Always give the effect size and what it is worth.
- **"Accept the null."** Say "fail to reject".
- **Testing hypotheses suggested by the same data.** Split the data, or test on new data.

## Practice

:::qa [Testing|1] Explain Type I and Type II errors for a spam filter. Which is worse?
Take "not spam" as the null. Type I: a real email goes to spam. Type II: spam reaches the inbox. For most people a lost job offer is worse than an extra advert, so the threshold is set to make Type I errors rare. State which hypothesis is the null first, because the labels swap if you reverse it.
:::

:::qa [Testing|1] What happens to the p-value as the sample size grows?
If there is any real difference, however tiny, it heads toward zero. If the null is exactly true, it does not settle: it stays uniform between 0 and 1. So with huge samples nearly everything is "significant", and the effect size should drive the decision.
:::

:::qa [Testing|2] What is the distribution of the p-value when the null is true? Why does it matter?
Uniform on 0 to 1, for a continuous statistic. That is what makes $P(p < 0.05) = 5\%$. It gives a practical check: run many A/A tests, where both groups get the same product, and plot their p-values. If the histogram is not flat, your variance estimate or your randomisation is broken.
:::

:::qa [Testing|2] You ran the test on 12 country segments. One shows p = 0.03. Your PM wants to launch there. What do you say?
With 12 segments and no effects, the chance of at least one p below 0.05 is $1 - 0.95^{12} = 46\%$. A Bonferroni threshold would be 0.004. First test whether the effect *differs* between countries (an interaction test). If there is a plausible reason for that country, run a dedicated test there. Otherwise treat it as noise.
:::

:::qa [Testing|2] A colleague says "the test had 95% confidence, so there is a 5% chance we're wrong". Correct them.
The 5% is the false alarm rate *among changes that do nothing*. The chance that this particular significant result is wrong depends on how often our ideas work and on power. If 10% of ideas work and power is 80%, about 22% of significant wins are false.
:::

:::qa [Testing|3] What is the Neyman-Pearson lemma, in plain words?
For two fully specified hypotheses, the best test at a given false alarm rate rejects when the likelihood ratio, how much better $H_1$ explains the data than $H_0$, exceeds a threshold. No other test has more power. The ROC curve of the likelihood ratio is the best possible one, and this is why a well-trained classifier, which estimates that ratio, is the right score to threshold.
:::

:::qa [Testing|3] You combine two independent tests of the same hypothesis with p = 0.06 and p = 0.07. Are they significant together?
Yes. Fisher's method: $-2(\ln 0.06 + \ln 0.07) = 10.95$, compared with a chi-square with 4 degrees of freedom, gives $p = 0.027$. Alternatively, if both effects point the same way, combine the estimates by inverse variance. It is only fair if you would have reported both tests whatever they showed.
:::

:::keys Key takeaways
- The p-value is $P(\text{data this extreme} \mid \text{no effect})$. To judge whether an effect is real, add the base rate.
- $n \approx 16\sigma^2/\delta^2$ per group for 80% power.
- Pick one primary metric. Use BH across many.
- To show "no worse", choose a margin and test against it.
:::

## References

1. Wasserstein and Lazar. [The ASA's statement on p-values: context, process, and purpose](https://doi.org/10.1080/00031305.2016.1154108). The American Statistician 70(2), 2016.
2. Kohavi, Deng and Vermeer. [A/B testing intuition busters](https://exp-platform.com/abtestingintuitionbusters/). KDD 2022. The false-positive figures for several companies are in the authors' [slides](https://docs.google.com/presentation/d/18U3rlRmNMUaRvM4JlsuXidpiI8AylWBf/htmlpresent).
