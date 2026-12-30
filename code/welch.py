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
