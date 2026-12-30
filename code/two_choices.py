import numpy as np
rng = np.random.default_rng(71)
n = 100_000
one = np.bincount(rng.integers(0, n, n), minlength=n).max()
load = np.zeros(n, int)
for a, b in rng.integers(0, n, (n, 2)):
    load[a if load[a] <= load[b] else b] += 1
print("fullest of 100,000 servers:  one random choice", one, "  best of two", load.max())
