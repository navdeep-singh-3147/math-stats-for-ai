import numpy as np
from scipy import stats
rng = np.random.default_rng(83)
print("power   significant estimates overstate by   wrong sign")
for power in (0.80, 0.50, 0.20, 0.08):
    lo, hi = 0.0, 5.0                                         # find the true effect, in SEs, that gives this power
    for _ in range(50):
        d = (lo + hi) / 2
        lo, hi = (d, hi) if stats.norm.sf(1.96 - d) + stats.norm.cdf(-1.96 - d) < power else (lo, d)
    z = rng.normal(d, 1, 2_000_000); sig = z[abs(z) > 1.96]
    print(f"{power:4.0%} {np.mean(abs(sig)) / d:20.1f} x {np.mean(sig < 0):26.1%}")
