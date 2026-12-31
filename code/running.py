import numpy as np
class Running:
    def __init__(s): s.n = 0; s.mean = 0.0; s.m2 = 0.0
    def add(s, x):
        s.n += 1; d = x - s.mean; s.mean += d / s.n; s.m2 += d * (x - s.mean)
    def var(s): return s.m2 / (s.n - 1)
x = 1e9 + np.random.default_rng(239).normal(0, 1, 100_000)       # large values with a small spread
r = Running()
for v in x: r.add(v)
naive = (np.sum(x * x) - np.sum(x)**2 / len(x)) / (len(x) - 1)
print(f"true {x.var(ddof=1):.4f}   running {r.var():.4f}   from sums of squares {naive:.4f}")
