import numpy as np
rng = np.random.default_rng(23)

def arm(n):
    ctr = rng.beta(2, 18, n); views = rng.geometric(0.05, n)       # each user has their own click rate
    return rng.binomial(views, ctr), views

def naive(y, x):
    p = y.sum() / x.sum(); return p, p * (1 - p) / x.sum()
def delta(y, x):
    n, R = len(y), y.sum() / x.sum(); c = np.cov(y, x)
    return R, (c[0, 0] - 2 * R * c[0, 1] + R * R * c[1, 1]) / (n * x.mean() ** 2)

hits = {"naive, views as rows": 0, "delta method, users": 0}
reps = 3000
for _ in range(reps):                                             # A/A tests: no true difference
    A, B = arm(1000), arm(1000)
    for name, f in zip(hits, (naive, delta)):
        (pa, va), (pb, vb) = f(*A), f(*B)
        hits[name] += abs(pb - pa) / np.sqrt(va + vb) > 1.96
for k, v in hits.items(): print(f"{k:24} false alarm rate {v / reps:.1%}")
