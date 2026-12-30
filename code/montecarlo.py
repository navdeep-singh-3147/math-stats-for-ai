import numpy as np
from scipy import stats
rng = np.random.default_rng(61); n = 100_000

# Rare event: P(Z > 4.5) for a standard normal. Truth is about 3.4 in a million.
truth = stats.norm.sf(4.5)
plain = rng.normal(size=n) > 4.5
x = rng.normal(4.5, 1, n)                                     # sample around the rare region...
w = np.exp(-4.5 * x + 4.5**2 / 2)                             # ...and undo it: density ratio
imp = (x > 4.5) * w
print(f"truth                {truth:.3e}")
print(f"plain Monte Carlo    {plain.mean():.3e}   ({plain.sum()} hits in {n:,})")
print(f"importance sampling  {imp.mean():.3e}   standard error {imp.std() / np.sqrt(n):.1e}")

# Variance reduction on E[exp(U)], truth e - 1
u = rng.random(n)
g = np.exp(u); anti = (np.exp(u) + np.exp(1 - u)) / 2
theta = np.cov(g, u)[0, 1] / u.var(); ctrl = g - theta * (u - 0.5)
for name, v in {"plain": g, "antithetic pairs": anti, "control variate": ctrl}.items():
    print(f"{name:18} {v.mean():.5f}   variance {v.var():.5f}")
print("truth             ", round(np.e - 1, 5))
