eb: Applied · 6 of 7
title: Statistics for LLM systems
lead: Where classical statistics meets agents, retrieval and judges. How sampling works, how to compare two prompts honestly, how much to trust an LLM judge, and how reliability multiplies along a chain of steps.
meta: Runnable: eval_compare.py, judge.py | 1 simulator
---
## The question behind this page

You change a prompt in your RAG system. On 200 questions, accuracy goes from 78% to 81%. Do you deploy? Most teams would. The honest answer depends on numbers they did not record: on how many questions the two versions disagreed.

## Sampling a token is sampling from a distribution

A language model outputs a score (**logit**) $z_i$ for each token. **Softmax** turns the scores into probabilities, and **temperature** $T$ controls the spread:

$$p_i = \frac{e^{z_i/T}}{\sum_j e^{z_j/T}}$$

:::sim softSim | Simulator · Temperature and top-p | scores invented for this demo
:::

- $T \to 0$ always picks the top token (greedy). $T = 1$ uses the model's own probabilities. $T > 1$ flattens them.
- Temperature multiplies the *log odds* between two tokens by $1/T$. Halving $T$ squares every ratio: 4 to 1 becomes 16 to 1.
- **Top-k** keeps the $k$ most likely tokens. **Top-p** keeps the smallest set whose probabilities reach $p$, so it adapts to how sure the model is.
- Temperature 0 does not guarantee identical outputs in practice. Floating-point sums can differ with batching and hardware, and near ties flip. Measure the variation, and do not assume it away.

**Perplexity** is $\exp(\text{average negative log-likelihood per token})$. A perplexity of 8 means the model is as unsure, on average, as when choosing among 8 equally likely tokens. It is not comparable across different tokenisers.

## Comparing two versions

Both versions answered the **same questions**, so the data is paired. Miller's paper on evaluation statistics recommends exactly this: analyse question-level differences, not two separate averages. It also recommends reporting standard errors, and clustering them when questions come in related groups [[1]].

```text Example: 78% against 81% on 200 questions
                    New right    New wrong
Old right              150           6
Old wrong               12          32

Old: 156/200 = 78%.   New: 162/200 = 81%.
Only 18 questions changed: 12 better, 6 worse.
If the versions were equally good, 12 or more out of 18 on one side, either way:
   p = 0.24 (exact sign test)
Not enough evidence. Read those 18 cases, then add questions.
```

```python eval_compare.py
import numpy as np
from scipy import stats
rng = np.random.default_rng(53)

b, c = 12, 6                                              # fixed by the new version, broken by it
print("exact McNemar p =", round(stats.binomtest(b, b + c).pvalue, 3))

# Paired and unpaired error bars for the same difference
n, d = 200, (b - c) / 200
paired = np.sqrt((b + c) / n - d**2) / np.sqrt(n)
unpaired = np.sqrt(.78 * .22 / n + .81 * .19 / n)
print(f"difference {d:+.1%}   paired +/- {1.96*paired:.1%}   unpaired +/- {1.96*unpaired:.1%}")

# More questions or more repeats? Budget: 1,000 runs.
q_sd, run_noise = 1.6, None
def se(questions, repeats, reps=3000):
    m = []
    for _ in range(reps):
        p = 1 / (1 + np.exp(-(1.2 + q_sd * rng.normal(size=questions))))      # some questions are hard
        m.append(rng.binomial(repeats, p).mean() / repeats)
    return np.std(m)
for q, r in [(1000, 1), (500, 2), (200, 5), (50, 20)]:
    print(f"{q:5} questions x {r:2} repeats: standard error {se(q, r):.2%}")

need = lambda delta, disagree: int(np.ceil((1.96 * np.sqrt(disagree) + 0.84 * np.sqrt(disagree - delta**2))**2 / delta**2))
print("questions for 80% power, 3-point gain, 9% of answers change :", need(.03, .09))
print("questions for 80% power, 3-point gain, 25% of answers change:", need(.03, .25))
```

Three lessons.

1. **Pair.** The paired error bar is about half as wide, for free.
2. **Prefer questions to repeats.** With the same 1,000 runs, 1,000 different questions give a far smaller error than 50 questions 20 times. Repeats help when you compare versions on noisy tasks, or need consistency per question.
3. **Plan the size** from how often the versions disagree, which a small pilot tells you.

If several questions share one source document, cluster by document. In Anthropic's experience, clustered standard errors on popular evals can be over three times as large as the naive ones [[2]].

## Trusting an LLM judge

A judge is a measuring instrument with its own error rates. Before you rely on it, compare it with people on a sample.

**Cohen's kappa** measures agreement beyond what chance would give:

$$\kappa = \frac{p_o - p_e}{1 - p_e}$$

```text Example: 90% agreement that means little
200 answers. Humans pass 180. The judge passes everything.
Observed agreement  p_o = 180/200 = 0.90
By chance           p_e = 0.9 x 1.0 + 0.1 x 0.0 = 0.90
kappa = 0. The judge has learned nothing.
```

Even a decent judge produces a **biased** pass rate. If it passes 95% of good answers and also 20% of bad ones, you can correct for it, as you would for an imperfect medical test:

$$\hat p = \frac{\text{judge pass rate} - \text{FPR}}{\text{TPR} - \text{FPR}}$$

```python judge.py
import numpy as np
rng = np.random.default_rng(59)

true_rate = 0.70; TPR, FPR = 0.95, 0.20
def judge(truth): return np.where(truth, rng.random(len(truth)) < TPR, rng.random(len(truth)) < FPR)

raw, corrected, small = [], [], []
for _ in range(2000):
    big = rng.random(5000) < true_rate                      # judge scores all of these
    lab = rng.random(400) < true_rate                       # humans label these too
    jb, jl = judge(big), judge(lab)
    tpr, fpr = jl[lab].mean(), jl[~lab].mean()              # judge's error rates, estimated
    raw.append(jb.mean()); corrected.append((jb.mean() - fpr) / (tpr - fpr)); small.append(lab.mean())
for name, v in {"judge pass rate, uncorrected": raw, "corrected with 400 labels": corrected, "400 human labels only": small}.items():
    print(f"{name:30} average {np.mean(v):.3f}   spread {np.std(v):.3f}   (truth {true_rate})")
```

The uncorrected number is precise and wrong. The corrected one is right on average, though not much tighter than the human labels alone, because the judge's error rates are themselves estimated from 400 examples. A judge earns its keep when it is accurate, and for *comparing* versions, where a constant bias mostly cancels. It does not cancel if one version writes in a style the judge favours. Test for known biases: swap the order of the two answers, and check whether longer answers win.

## Reliability multiplies

If each step of an agent succeeds with probability $p$ independently, $k$ steps all succeed with probability $p^k$.

| Per-step success | 5 steps | 10 steps | 20 steps |
|---|---|---|---|
| 90% | 59% | 35% | 12% |
| 95% | 77% | 60% | 36% |
| 99% | 95% | 90% | 82% |

A check that catches a failed step 80% of the time and allows one retry raises 95% per step to about $0.95 + 0.05 \times 0.8 \times 0.95 = 98.8\%$, and ten steps go from 60% to 89%. This is the arithmetic behind verification steps.

Two related numbers for repeated runs: **pass@k** is the chance that at least one of $k$ runs succeeds, and **pass^k** is the chance that all do. At 75% per run and $k = 3$: 98% and 42%. Use the second when each user gets one attempt and you promised consistency.

## Retrieval metrics are averages over queries

Recall@k, MRR and nDCG are computed per query and then averaged. So the **query** is the unit, and everything above applies: pair by query, bootstrap over queries, and expect a wide interval with 50 queries. Two extra cautions:

- **Labels are incomplete.** A new retriever that finds relevant passages nobody judged is scored as wrong. Judge the new results before comparing.
- **Averages hide groups.** Split by query type. A gain on easy queries can cover a loss on rare identifiers.

:::say Say it in the interview: "how do you know your new prompt is better?"
"I run both on the same fixed set of questions, drawn from production traffic and past failures. I look at the questions where they disagree, because only those carry information, and use McNemar's test or a paired bootstrap for the interval. If the judge is a model, I first check it against a few hundred human labels, with kappa and its two error rates. I report the difference with its interval, plus cost and latency. And I'd confirm with an online test, since offline questions never fully match what users ask."
:::

## Worked by hand

### Softmax and temperature with three words

The model gives scores: "tea" 2, "coffee" 1, "juice" 0.

| | Score | $e^{score}$ | Probability at $T=1$ | At $T=0.5$ | At $T=2$ |
|---|---|---|---|---|---|
| tea | 2 | 7.39 | 66.5% | 86.7% | 50.6% |
| coffee | 1 | 2.72 | 24.5% | 11.7% | 30.7% |
| juice | 0 | 1.00 | 9.0% | 1.6% | 18.6% |

:::walk
1. Raise $e$ to each score. That makes everything positive.
2. Add them up: 11.11.
3. Divide each by the sum. Now they are probabilities.
4. For temperature, divide the scores by $T$ first. At $T=0.5$ the scores become 4, 2, 0, so the gaps grow and the favourite wins more. At $T=2$ they become 1, 0.5, 0, and the choice is more even.
:::

**Top-p = 0.9** at $T=1$: tea (66.5%) + coffee (24.5%) = 91%, enough. Juice is dropped, and the rest are rescaled to 73% and 27%.

### Cross-entropy and perplexity for one sentence

The model gave the correct next words these probabilities: 0.5, 0.25, 0.8, 0.1.

```text Solution
Surprise of each word, -ln(p):     0.693    1.386    0.223    2.303
Average (the loss):                4.605 / 4   = 1.151
Perplexity:                        e^1.151     = 3.16
Reading: on average, as unsure as choosing among about 3 equally likely words.
The word it gave only 10% causes half of the total loss.
```

### Is version B better? By hand

Both versions answered the same 100 questions. B is right on 84, A on 78.

```text Look only at the disagreements
Both right 74,  both wrong 12,  only B right 10,  only A right 4
14 questions changed. If the versions were equal, each would be a coin flip.
Chance of 10 or more on one side out of 14, either way:    18%
A six-point gain, and luck does this almost one time in five. Collect more questions.
```

### Cohen's kappa by hand

A person and a judge model labelled 100 answers.

| | Judge: good | Judge: bad | Total |
|---|---|---|---|
| **Person: good** | 60 | 10 | 70 |
| **Person: bad** | 5 | 25 | 30 |
| **Total** | 65 | 35 | 100 |

```text Solution
Agreement seen          (60 + 25)/100                    = 0.85
Agreement by luck       both say good 0.70 x 0.65 = 0.455
                        both say bad  0.30 x 0.35 = 0.105   total 0.56
Kappa                   (0.85 - 0.56)/(1 - 0.56)         = 0.66
Reading: of the agreement that luck cannot explain, they reached two thirds.
```

Now look at *how* they disagree. The judge rejects 10 good answers and accepts 5 bad ones, so it is slightly strict. Read those 15 answers. They will improve your rubric more than any statistic.

## Going deeper

### Splitting the noise: questions, runs and judges

A single eval score varies for three reasons. With $Q$ questions, $R$ runs each and $J$ judgements per run:

$$\mathrm{Var}(\text{score}) \approx \frac{\sigma^2_{\text{question}}}{Q} + \frac{\sigma^2_{\text{run}}}{QR} + \frac{\sigma^2_{\text{judge}}}{QRJ}$$

Every term has $Q$ underneath. That is the algebra behind "more questions beat more repeats". For a *fixed* benchmark compared across versions, the first term cancels in the paired difference if question difficulty affects both equally, and then repeats become worth their cost.

```text Example: spending 2,000 runs on a paired comparison
Per-question difference: real variation in effect sd 0.15, run noise sd 0.45 per run in each version
SE = sqrt( (0.15² + 2 x 0.45²/R) / Q ),   with 2 x Q x R = 2,000 runs
Q = 1,000, R = 1     SE = sqrt(0.4275/1000)  = 2.07 points
Q =   200, R = 5     SE = sqrt(0.1035/200)   = 2.27 points
Q =    50, R = 20    SE = sqrt(0.0428/50)    = 2.92 points
Going from 1,000 questions to 200 costs only 10% here. If questions are expensive to write, repeat runs.
```

### Clustered standard errors by hand

```python cluster_eval.py
import numpy as np
rng = np.random.default_rng(131)
def data(docs=40, per=10):
    ease = rng.normal(0.9, 1.3, docs)                                  # some documents are hard
    return rng.random((docs, per)) < 1 / (1 + np.exp(-ease))[:, None]
truth = np.mean(1 / (1 + np.exp(-rng.normal(0.9, 1.3, 2_000_000))))
hit = np.zeros(2); width = np.zeros(2); R = 4000
for _ in range(R):
    x = data().astype(float); m = x.mean(); N = x.size
    naive = np.sqrt(m * (1 - m) / N)
    g = (x - m).sum(1); clustered = np.sqrt((g ** 2).sum() * len(g) / (len(g) - 1)) / N       # sum residuals inside a document first
    for i, s in enumerate((naive, clustered)): hit[i] += abs(m - truth) < 1.96 * s; width[i] += 1.96 * s
print("400 questions from 40 documents")
for n, h, w in zip(("treat as 400 independent", "cluster by document"), hit / R, width / R): print(f"{n:26} +/- {w:.1%}   really covers the truth {h:.0%}")
```

The recipe is in one line: add up the residuals *inside* each cluster, then square. If mistakes in a document go together, the sums are large, and the error bar grows.

### Prediction-powered inference: the modern way to use a judge

The correction shown earlier estimates two error rates. A simpler and more general version: use the judge everywhere, then correct with the average *gap* between human and judge on the labelled set.

$$\hat\theta = \underbrace{\frac1N\sum_{\text{all}} \text{judge}_i}_{\text{precise, biased}} + \underbrace{\frac1n\sum_{\text{labelled}}(\text{human}_i - \text{judge}_i)}_{\text{measures the bias}}$$

It is unbiased for any judge, good or bad. Its variance is roughly $\mathrm{Var}(\text{human} - \text{judge})/n$, so it beats using human labels alone when the judge agrees with them often enough. To be safe, scale the judge by a factor $\lambda$ chosen to minimise the variance. That is the CUPED idea again, with the judge as the covariate.

### Agreement measures beyond kappa

| Measure | Use | Watch |
|---|---|---|
| Cohen's kappa | Two raters, categories | Falls when one class is rare, even with good raters |
| Weighted kappa | Ordered scores, 1 to 5 | A miss by 1 costs less than a miss by 4 |
| Krippendorff's alpha | Many raters, missing labels | Same rarity problem |
| Gwet's AC1 | Very unbalanced classes | Less widely known, so explain it |

```text Example: the kappa paradox
Rater 1 and rater 2 agree on 95 of 100. Both say "safe" on 94, both "unsafe" on 1, and split on 5.
p_o = 0.95.   Rater 1 "safe" 97%, rater 2 "safe" 96%.   p_e = 0.97 x 0.96 + 0.03 x 0.04 = 0.932
kappa = (0.95 - 0.932)/(1 - 0.932) = 0.26
Low kappa, high agreement: there were too few unsafe cases to judge the raters. Oversample them.
```

### Ranking models from pairwise votes

The **Bradley-Terry** model sets $P(i \text{ beats } j) = \frac{e^{s_i}}{e^{s_i} + e^{s_j}}$. It is logistic regression with a column for each model: +1 for the first, −1 for the second. Elo is an online approximation. Add columns for known biases, such as answer order and length, and the strengths are then corrected for them. An Elo gap of 100 points corresponds to winning 64% of the time, and 20 points only to 53%, which takes about 2,400 votes to distinguish reliably from a tie.

### Watching a live system

Quality scores on production traffic arrive as a stream, so fixed-sample tests do not fit. A **CUSUM** chart adds up deviations from the target minus a small allowance, resets at zero, and alarms above a limit. It detects small lasting drops much faster than checking each day separately. Tune the limit by simulation to get, for example, one false alarm a quarter.

## Traps

- **Tuning the prompt on the test questions.** After 30 attempts, the best score is partly luck. Keep a held-out set.
- **One run per version with temperature on.** Run-to-run noise is mixed into the difference.
- **"Statistically tied" on a small eval does not mean equal.** See non-inferiority on the [Testing](#testing) page before switching to a cheaper model.
- **Averaging scores from different judges or judge versions.** A judge upgrade is a change of instrument.

## Practice

:::qa [LLM statistics|1] Your agent passes 45 of 50 cases. Give an interval. How would you halve it?
$\hat p = 90\%$. Wilson: about 79% to 96%. To halve the width you need four times the cases, 200. If cases come from only 10 templates, the true interval is wider still, because cases from the same template succeed or fail together.
:::

:::qa [LLM statistics|2] Self-consistency takes 5 samples and uses the majority answer. When does it help, and by how much?
If each sample is right with probability 0.7 and errors are independent and spread out, the majority of 5 is right with probability $\sum_{k=3}^5\binom5k 0.7^k 0.3^{5-k} = 83.7\%$. If each is right 40% of the time and the wrong answers coincide, voting makes it worse. Errors from one model are correlated, so real gains are smaller than the independent formula suggests.
:::

:::qa [LLM statistics|2] You A/B test two assistants. The unit is the user, but the metric is thumbs-up per message. What is wrong?
Several things. Messages from one user are correlated, so use the delta method or per-user averages. Few people give feedback, and they are not typical. And the treatment may change *how many* messages people send, which changes the denominator. A better primary metric is per user: tasks completed, or return within 7 days, with thumbs-up as a diagnostic.
:::

:::qa [LLM statistics|3] Is a model's probability for a token a calibrated probability that the statement is true?
No. It is the probability of that *token* given the text so far, which mixes truth with style and phrasing: "Paris" and "The city of Paris" share the same fact and split the mass. Post-training also changes the probabilities. To get usable confidence, sample several answers, group them by meaning and look at agreement, or train a separate estimator, then check its calibration on labelled data.
:::

:::qa [LLM statistics|3] How would you estimate the rate of a rare harmful output, such as 1 in 100,000?
Plain sampling needs around 300,000 samples just to say "below 1 in 100,000", by the rule of three. Use importance sampling or stratification: concentrate on risky prompts, measure the rate there, and weight back by how common those prompts are in traffic. The result depends on the weights, so audit them. A classifier can pre-screen outputs, if you also sample from what it clears, to estimate what it misses.
:::

:::keys Key takeaways
- Pair by question. Only disagreements carry information.
- More questions beat more repeats, and related questions need clustering.
- Measure a judge's two error rates before trusting its average.
- $p^k$ explains both why agents fail and why checks help.
:::

## References

1. Evan Miller. [Adding error bars to evals: a statistical approach to language model evaluations](https://arxiv.org/abs/2411.00640). 2024. Treats questions as a sample from a larger population, and gives formulas for standard errors, paired comparison and power.
2. Anthropic. [A statistical approach to model evaluations](https://www.anthropic.com/engineering/statistical-approach-to-model-evals). The short version of the paper's five recommendations.
