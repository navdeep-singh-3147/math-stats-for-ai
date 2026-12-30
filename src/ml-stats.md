eb: Applied · 5 of 7
title: Statistics for machine learning
lead: The statistical ideas inside every model you train and evaluate: why models overfit, what each metric really estimates, whether a probability can be trusted, how uncertain a test score is, and how to notice that the world has changed.
meta: Runnable: biasvar.py, calib.py, drift.py | 1 simulator
---
## The question behind this page

Your classifier has an AUC of 0.95, and the fraud team says 9 out of 10 alerts are wrong. Both are true. If you can explain why without notes, you understand prevalence, thresholds and precision, which is what the question tests.

## Bias, variance and overfitting

Imagine training the same model on many different samples of the same size. For one input $x$:

$$E\big[(y - \hat f(x))^2\big] = \underbrace{\big(E[\hat f(x)] - f(x)\big)^2}_{\text{bias}^2} + \underbrace{\mathrm{Var}(\hat f(x))}_{\text{variance}} + \underbrace{\sigma^2}_{\text{noise}}$$

**Bias**: the average prediction misses the truth, because the model is too simple. **Variance**: predictions jump around with the training sample, because the model is too flexible. **Noise**: cannot be reduced by any model.

```python biasvar.py
import numpy as np
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
rng = np.random.default_rng(41)
f = lambda x: np.sin(3 * x) + 0.5 * x
grid = np.linspace(0, 3, 60)[:, None]; noise = 0.4

def decompose(make, reps=120, n=150):
    P = []
    for _ in range(reps):
        x = rng.uniform(0, 3, (n, 1)); y = f(x[:, 0]) + rng.normal(0, noise, n)
        P.append(make().fit(x, y).predict(grid))
    P = np.array(P); b2 = np.mean((P.mean(0) - f(grid[:, 0])) ** 2); v = np.mean(P.var(0))
    return b2, v, b2 + v + noise ** 2

print(f"{'model':28}{'bias^2':>8}{'variance':>10}{'expected error':>16}")
for name, m in {"tree, depth 1": lambda: DecisionTreeRegressor(max_depth=1),
                "tree, depth 4": lambda: DecisionTreeRegressor(max_depth=4),
                "tree, unlimited depth": lambda: DecisionTreeRegressor(),
                "forest of 100 deep trees": lambda: RandomForestRegressor(100, n_jobs=-1)}.items():
    print(f"{name:28}" + "{:8.3f}{:10.3f}{:16.3f}".format(*decompose(m)))
```

A forest averages many high-variance, low-bias trees, keeping the low bias and cutting the variance. **Boosting** goes the other way: it adds many small high-bias models, each correcting what is left.

| Symptom | Likely cause | Try |
|---|---|---|
| Train error high, validation error similar | Bias | Richer model, better features, less regularisation |
| Train error low, validation error much higher | Variance | More data, regularisation, simpler model, averaging |
| Validation good, production bad | Leakage, drift, or a different population | Check the features at prediction time, and the split |

## Metrics as probabilities

Every classification metric is a conditional probability. Say it as one and you cannot confuse them.

| Metric | Is the probability | Depends on prevalence? |
|---|---|---|
| Recall (sensitivity, TPR) | $P(\text{flagged} \mid \text{positive})$ | No |
| False positive rate | $P(\text{flagged} \mid \text{negative})$ | No |
| Precision | $P(\text{positive} \mid \text{flagged})$ | **Yes** |
| AUC | $P(\text{score of a random positive} > \text{score of a random negative})$ | No |

:::sim rocSim | Simulator · Threshold, prevalence, precision | left: score distributions, right: ROC
:::

```text Example: the fraud team's complaint
Prevalence 0.5%. At the chosen threshold, recall = 80%, false positive rate = 4%.
Out of 100,000 orders: 500 fraud, 99,500 honest.
True alerts   500 x 0.80       = 400
False alerts  99,500 x 0.04    = 3,980
Precision     400 / 4,380      = 9.1%      so 9 of 10 alerts are wrong
AUC can still be 0.95. It never looks at prevalence.
```

For rare positives, look at the **precision-recall** curve and at precision among the number of alerts the team can handle. A random classifier has a PR-AUC equal to the prevalence, so 0.30 is excellent when prevalence is 0.5%.

### Choosing the threshold

If a missed fraud costs $C_{FN}$ and a false alarm costs $C_{FP}$, flag when the calibrated probability exceeds

$$p^* = \frac{C_{FP}}{C_{FP} + C_{FN}}$$

With a ₹50 review cost and an average loss of ₹4,000 per missed fraud, the threshold is $50/4050 = 1.2\%$, far below 0.5. The formula assumes the probabilities are honest, which brings us to calibration.

## Calibration: do the probabilities mean anything?

A model is **calibrated** if, among cases given a 70% probability, about 70% are positive. AUC does not check this: square every score and AUC stays the same.

```python calib.py
import numpy as np
from sklearn.metrics import roc_auc_score, brier_score_loss, log_loss
from scipy.optimize import minimize_scalar
rng = np.random.default_rng(43)
sig = lambda z: 1 / (1 + np.exp(-z))

true_logit = rng.normal(-1, 1.2, 40_000)
y = rng.random(40_000) < sig(true_logit)
raw = 2.5 * true_logit                                  # ranks perfectly, far too confident

def ece(p, y, bins=10):
    b = np.minimum((p * bins).astype(int), bins - 1)
    return sum(abs(p[b == k].mean() - y[b == k].mean()) * np.mean(b == k) for k in range(bins) if np.any(b == k))
def report(name, p): print(f"{name:20} AUC {roc_auc_score(y[V], p):.3f}   Brier {brier_score_loss(y[V], p):.3f}   log loss {log_loss(y[V], p):.3f}   ECE {ece(p, y[V]):.3f}")

C, V = slice(0, 10_000), slice(10_000, None)            # calibration set, test set
T = minimize_scalar(lambda t: log_loss(y[C], sig(raw[C] / t)), bounds=(.1, 10), method="bounded").x
report("overconfident", sig(raw[V]))
report(f"temperature T={T:.2f}", sig(raw[V] / T))
```

**Temperature scaling** divides all logits by one number fitted on held-out data. The ranking, and so the AUC and accuracy at the matching threshold, does not change. Guo and colleagues tested deep networks on image and document classification, found that modern ones were poorly calibrated, usually too confident, and that this one-parameter fix was often the most effective of those they compared [[1]].

- **Platt scaling** fits a logistic curve. **Isotonic regression** fits any rising curve and needs more data.
- **Log loss** and the **Brier score** (mean squared error of probabilities) are **proper scoring rules**: you get the best expected score only by reporting your true belief. Accuracy is not one.
- If you oversample positives in training, the probabilities are inflated. Correct by multiplying the odds by (true odds / training odds).

## How sure are you of that test score?

An accuracy of 91% on 1,000 examples has a standard error of $\sqrt{0.91 \times 0.09/1000} = 0.9$ points, so 89.2% to 92.8%. A model at 92% is not clearly better.

- **Compare on the same examples** with McNemar's test or a paired bootstrap. It is far more sensitive than comparing two separate scores.
- **Cross-validation folds are not independent**, since they share training data. The spread of 5 fold scores understates the uncertainty.
- **You tuned on it, so it is not a test set.** Keep a final set untouched, or use nested cross-validation.
- **Resample the right unit.** Many rows per patient or per user need a grouped split and a grouped bootstrap.

## Information measures

| Quantity | Formula | Plain meaning |
|---|---|---|
| Entropy | $H(p) = -\sum p\log p$ | Average surprise; the fewest bits per outcome |
| Cross-entropy | $H(p,q) = -\sum p\log q$ | Average surprise if you believe $q$ but reality is $p$ |
| KL divergence | $\sum p\log\frac{p}{q} = H(p,q) - H(p)$ | The extra cost of believing $q$. Never negative, not symmetric |
| Mutual information | $H(Y) - H(Y \mid X)$ | How much knowing $X$ reduces uncertainty about $Y$ |

```text Example: information gain in a decision tree
100 customers, 50 churn.                Entropy = 1 bit
Split on "contract type":
  Monthly: 60 customers, 45 churn (75%)   entropy 0.811
  Yearly:  40 customers,  5 churn (12.5%) entropy 0.544
After the split: 0.6 x 0.811 + 0.4 x 0.544 = 0.704
Information gain = 1 - 0.704 = 0.296 bits. The tree picks the split with the largest gain.
```

**Forward or reverse KL?** Minimising $KL(p \| q)$ makes $q$ cover everywhere $p$ has mass (this is maximum likelihood). Minimising $KL(q \| p)$ makes $q$ settle on one mode, as in variational inference.

## Drift: has the world changed?

| Type | What changed | Example | Detect with |
|---|---|---|---|
| Covariate shift | $P(X)$ | A new city launches | Feature distributions |
| Label shift | $P(Y)$ | Fraud doubles in the festive season | Prediction rates, labels |
| Concept drift | $P(Y \mid X)$ | Fraudsters change tactics | Performance on fresh labels only |

The **population stability index** (PSI) sums $(a_i - e_i)\ln(a_i/e_i)$ over bins. Common rules of thumb read below 0.1 as stable and above 0.25 as a real shift.

```python drift.py
import numpy as np
from scipy import stats
rng = np.random.default_rng(47)
def psi(ref, new, bins=10):
    q = np.quantile(ref, np.linspace(0, 1, bins + 1)[1:-1])
    e, a = (np.bincount(np.searchsorted(q, x), minlength=bins) / len(x) + 1e-6 for x in (ref, new))
    return np.sum((a - e) * np.log(a / e))
ref = rng.normal(0, 1, 100_000)
for label, x in {"no change": rng.normal(0, 1, 100_000), "mean + 0.03 sd": rng.normal(.03, 1, 100_000),
                 "mean + 0.6 sd": rng.normal(.6, 1, 100_000)}.items():
    print(f"{label:16} KS p-value {stats.ks_2samp(ref, x).pvalue:8.1e}   PSI {psi(ref, x):.3f}")
```

The middle row is the lesson. With 100,000 rows, a tiny harmless change is "highly significant". Alert on the *size* of the shift, weighted by how much the model relies on that feature, and not on a p-value.

:::say Say it in the interview: "explain the bias-variance trade-off"
"Imagine retraining on many samples. Bias is how far the average prediction is from the truth, and variance is how much predictions change between samples. A straight line fitted to a curve has high bias. A tree grown to single leaves has high variance. Total error is bias squared plus variance plus noise, so the best model balances them. In practice I read it from the learning curves: a high training error means bias, and a large gap to validation means variance. Very large neural networks complicate the picture, because test error can fall again past the point where they fit the training data perfectly, which is called double descent."
:::

## Worked by hand

### Every classification metric from one table

A model checked 1,000 emails.

| | Predicted spam | Predicted fine | Total |
|---|---|---|---|
| **Really spam** | 80 (true positive) | 20 (missed) | 100 |
| **Really fine** | 45 (false alarm) | 855 (true negative) | 900 |
| **Total** | 125 | 875 | 1,000 |

```text Say each one as a question
Accuracy    of all emails, how many right?               (80 + 855)/1000 = 93.5%
Precision   of those marked spam, how many really are?    80/125          = 64%
Recall      of real spam, how much did we catch?          80/100          = 80%
FPR         of fine emails, how many were wrongly hit?    45/900          = 5%
F1          2 x 0.64 x 0.80 / (0.64 + 0.80)                              = 0.711
Baseline    always say "fine"                             900/1000        = 90% accuracy
```

93.5% accuracy sounds excellent until you see that doing nothing scores 90%.

### AUC by counting pairs

Five customers with their scores. Two churned.

```text Churned: 0.9, 0.4.    Stayed: 0.7, 0.3, 0.2
Compare every churned with every stayed customer:
0.9 beats 0.7, 0.3, 0.2         3 wins
0.4 beats 0.3, 0.2 but not 0.7  2 wins
AUC = 5 wins out of 6 pairs = 0.83
```

So if you pick one churner and one stayer at random, the model ranks them correctly 83% of the time.

### Checking calibration by hand

Group the predictions and compare what was promised with what happened.

| Predicted chance | Cases | Average predicted | Really happened | Gap |
|---|---|---|---|---|
| 0 to 20% | 500 | 10% | 11% | 1 |
| 20 to 50% | 300 | 35% | 25% | 10 |
| 50 to 100% | 200 | 75% | 55% | 20 |

ECE is the average gap, weighted by the number of cases: 0.5 × 1 + 0.3 × 10 + 0.2 × 20 = 7.5 points. This model is too confident at the top. When it says 75%, believe 55%.

### Overfitting explained by an exam

One student memorises last year's answers. Another learns the subject. On last year's paper, the first scores 100% and the second 85%. On a *new* paper, the first scores 45% and the second 83%.

- The old paper is the **training error**, and the new one the **test error**.
- The first student has high **variance**: change the paper and the score collapses.
- A student who always answers "42" has high **bias**: consistent, and consistently wrong.
- Using the test paper for revision is **leakage**. The score no longer means anything.

### PSI by hand

Did the age mix of users change since training?

| Age group | Training share | Now | (Now − Train) × ln(Now/Train) |
|---|---|---|---|
| 18–30 | 50% | 40% | (−0.10)(−0.223) = 0.022 |
| 31–50 | 30% | 30% | 0 |
| 51+ | 20% | 30% | (0.10)(0.405) = 0.041 |

PSI = 0.063, below 0.1. A small shift: note it, and do not retrain because of it alone.

## Going deeper

### Deriving the bias-variance decomposition

Let $\bar f(x) = E[\hat f(x)]$. Write $y - \hat f = (y - f) + (f - \bar f) + (\bar f - \hat f)$, square it, and take expectations. The three cross terms vanish: the noise has mean zero and is independent of the training set, and $\hat f - \bar f$ has mean zero by definition. What is left is noise + bias² + variance. This tidy sum is special to squared error. For 0-1 loss the parts interact, and more variance can even *reduce* the error where the average prediction is on the wrong side.

### AUC equals a probability: the proof, and its standard error

The ROC curve plots TPR against FPR. The area is $\int TPR\,d(FPR)$: as the threshold passes the score $s$ of a random negative, TPR is the chance that a random positive scores above $s$. Averaging over negatives gives $P(S^+ > S^-)$. Ties count one half.

An approximate standard error (Hanley-McNeil) shows what drives the precision: mostly the **smaller class**.

```python auc_se.py
import numpy as np
from scipy import stats
rng = np.random.default_rng(127)
def se(auc, pos, neg):
    q1, q2 = auc / (2 - auc), 2 * auc ** 2 / (1 + auc)
    return np.sqrt((auc * (1 - auc) + (pos - 1) * (q1 - auc ** 2) + (neg - 1) * (q2 - auc ** 2)) / (pos * neg))
d = np.sqrt(2) * stats.norm.ppf(0.85)
for pos, neg in ((50, 950), (50, 100_000), (500, 9_500)):
    m = min(neg, 5000); sims = [stats.mannwhitneyu(rng.normal(d, 1, pos), rng.normal(0, 1, m)).statistic / (pos * m) for _ in range(800)]
    print(f"{pos:>4} positives, {neg:>7,} negatives:  AUC 0.85 +/- {1.96 * se(.85, pos, neg):.3f}   simulated +/- {1.96 * np.std(sims):.3f}")
```

A hundred times more negatives hardly helps. Collect positives.

### Calibration and ranking can be separated

The Brier score splits into **calibration − resolution + base-rate uncertainty**. Resolution is how far the groups' true rates spread from the average. A model that always predicts the base rate is perfectly calibrated and useless. That is why calibration should always be reported beside AUC or log loss.

**ECE has problems of its own**: it depends on the number of bins, and is biased upwards in small samples, because random deviations never cancel. Use equal-count bins, state the number, and compare with the ECE of a perfectly calibrated model on the same sample size.

### Thresholds with limited capacity

If reviewers can handle 200 cases a day, the cost formula no longer applies. Rank by **expected value saved** (probability × amount) and take the top 200. Ranking by probability alone sends reviewers to many small, certain frauds and misses the large, likely ones.

### Learning curves and extrapolation

Validation error often follows $a + b\,n^{-c}$. Fit it on subsets of the data and you can forecast what twice the data will buy.

```text Example: should we label 50,000 more?
n = 5,000: 14.0%    10,000: 12.0%    20,000: 10.6%    40,000: 9.6%
Gains per doubling: 2.0, 1.4, 1.0, so each is about 0.7 of the last
Next doubling (80,000):  9.6 - 0.7 = 8.9%
Floor if this continues: 9.6 - 0.7/(1 - 0.7) = 7.3%
If the product needs 5%, more of the same data will not get there. Change the features or the model.
```

### Correcting for covariate shift

If only $P(X)$ changed, reweight training rows by $w(x) = p_{new}(x)/p_{old}(x)$. You do not need either density: train a classifier to tell old rows from new, and use its odds, $\frac{P(\text{new}\mid x)}{P(\text{old}\mid x)}$, scaled by the sample sizes. The AUC of that classifier is itself a good drift alarm: 0.5 means that nothing has changed. If a few weights are huge, the new region was barely seen in training, and no reweighting can invent the missing data.

### Double descent

As parameters increase, test error falls, rises to a peak near the point where the model can just fit the training data exactly, then **falls again**. At the peak there is only one way to fit the data, and it is erratic. Beyond it there are many, and gradient descent tends to find a smooth one. The classical U-shaped curve is the left part of a longer story. Regularisation tuned well largely removes the peak.

## Traps

- **Accuracy on imbalanced data.** At 0.5% fraud, "never fraud" scores 99.5%.
- **Comparing PR-AUC across datasets** with different prevalence.
- **Target leakage**: a feature filled in after the outcome. A suspiciously high AUC is the first sign.
- **Averaging metrics over folds with few positives.** Pool the predictions instead.

## Practice

:::qa [ML statistics|1] Your model's AUC is 0.5. And if it is 0.2?
0.5 means it ranks no better than chance. 0.2 means it ranks *worse* than chance, consistently, so flipping the score gives 0.8. In practice, 0.2 suggests that labels were swapped or that a relationship reversed between training and test.
:::

:::qa [ML statistics|2] Explain bagging through the variance of an average.
Averaging $B$ trees, each with variance $\sigma^2$ and pairwise correlation $\rho$, gives variance $\rho\sigma^2 + \frac{1-\rho}{B}\sigma^2$. More trees remove only the second term. Random forests also lower $\rho$ by trying a random subset of features at each split. Bias stays that of one tree, so the trees are grown deep.
:::

:::qa [ML statistics|2] What share of rows is left out of a bootstrap sample? Why is it useful?
$(1 - 1/n)^n \to e^{-1} \approx 36.8\%$. Those out-of-bag rows act as a validation set for the tree that did not see them, so a random forest gets an honest error estimate with no separate split.
:::

:::qa [ML statistics|2] You trained on data balanced 50/50. Production has 1% positives. The model outputs 0.8. What is the real probability?
Correct the odds. Model odds: $0.8/0.2 = 4$. Training odds were 1, true odds are $0.01/0.99 = 0.0101$. Corrected odds: $4 \times 0.0101 = 0.0404$, so the probability is 3.9%.
:::

:::qa [ML statistics|3] How can you estimate offline how a new ranking policy would perform, using logs from the old one?
Inverse propensity scoring: average $r_i \times \frac{\pi_{new}(a_i \mid x_i)}{\pi_{old}(a_i \mid x_i)}$. It is unbiased if the old policy gave every relevant action some chance, and you logged those probabilities. Variance explodes when the policies differ a lot. Fixes: clip the weights (some bias), self-normalise, or use a doubly robust estimator that adds a reward model. If the old policy was deterministic, the data contains no information about the actions it never took.
:::

:::qa [ML statistics|3] Why does L2 regularisation help even if the true weights are not small?
It trades bias for variance. For one standardised coefficient, ridge gives $\hat\beta/(1 + \lambda/n)$. For small $\lambda$ the bias squared grows like $\lambda^2$ while variance falls like $\lambda$, so there is always some $\lambda > 0$ that lowers the total error. The best value is roughly the noise variance over the squared coefficient, so larger true weights call for less shrinkage.
:::

:::keys Key takeaways
- State each metric as a conditional probability. Only precision depends on prevalence.
- AUC checks ranking, and calibration checks honesty. You need both to set a threshold by cost.
- Put an interval on every test score, and compare models on the same rows.
- Judge drift by size, not by p-value.
:::

## References

1. Guo, Pleiss, Sun and Weinberger. [On calibration of modern neural networks](https://arxiv.org/abs/1706.04599). ICML 2017.
2. scikit-learn. [Probability calibration](https://scikit-learn.org/stable/modules/calibration.html). Platt scaling and isotonic regression in practice.
