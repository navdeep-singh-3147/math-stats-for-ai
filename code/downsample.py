import numpy as np, statsmodels.api as sm
rng = np.random.default_rng(101); n = 1_000_000
x = rng.normal(size=n); y = rng.random(n) < 1 / (1 + np.exp(-(-6 + 1.0 * x)))
keep = y | (rng.random(n) < 0.02)                                     # all positives, 2% of negatives
full = sm.Logit(y, sm.add_constant(x)).fit(disp=0); small = sm.Logit(y[keep], sm.add_constant(x[keep])).fit(disp=0)
print(f"all rows    {n:>9,}  intercept {full.params[0]:.2f}  slope {full.params[1]:.3f} (SE {full.bse[1]:.3f})")
print(f"downsampled {keep.sum():>9,}  intercept {small.params[0]:.2f}  slope {small.params[1]:.3f} (SE {small.bse[1]:.3f})")
print(f"corrected intercept: {small.params[0]:.2f} + ln(0.02) = {small.params[0] + np.log(0.02):.2f}")
