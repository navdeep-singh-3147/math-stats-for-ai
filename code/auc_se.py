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
