import numpy as np
from itertools import combinations
rng = np.random.default_rng(109)
base = rng.normal(100, 15, 12)                                     # 12 cities, last year's level
y = base + rng.normal(4, 3, 12); treated = np.array([0, 3, 4, 7, 8, 11]); y[treated] += 6
growth = y - base
stat = lambda idx, v: v[list(idx)].mean() - np.delete(v, list(idx)).mean()
for name, v in (("raw level", y), ("change from last year", growth)):
    obs = stat(treated, v); null = [stat(c, v) for c in combinations(range(12), 6)]
    print(f"{name:22} effect {obs:5.1f}   p = {np.mean(np.abs(null) >= abs(obs) - 1e-9):.3f}   ({len(null)} possible assignments)")
