import numpy as np
from scipy.stats import norm
rng = np.random.default_rng(211)
print("chance that the highest point is above 1 standard deviation; the mirror says", round(2 * norm.sf(1), 3))
for steps in (20, 200, 2000):
    top = np.concatenate([np.cumsum(rng.normal(0, steps**-.5, (4000, steps)), 1).max(1) for _ in range(10)])
    print(f"  checked {steps:5} times along the path: {np.mean(top >= 1):.3f}")
