import numpy as np
from scipy import stats
rng = np.random.default_rng(13)
reps, T = 2000, 156                                         # 3 years of weekly data

def false_alarm(make, diff=False):
    hits, big = 0, 0
    for _ in range(reps):
        a, b = make(), make()
        if diff: a, b = np.diff(a), np.diff(b)
        r, p = stats.pearsonr(a, b); hits += p < .05; big += abs(r) > .5
    return f"p < 0.05 in {hits/reps:4.0%}   |r| > 0.5 in {big/reps:4.0%}"

walk = lambda: np.cumsum(rng.normal(size=T))
print("independent noise           ", false_alarm(lambda: rng.normal(size=T)))
print("independent random walks    ", false_alarm(walk))
print("the same walks, differenced ", false_alarm(walk, diff=True))
