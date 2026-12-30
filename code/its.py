import numpy as np, statsmodels.api as sm
rng = np.random.default_rng(103)
T, t0 = 180, 120; t = np.arange(T)
other = 100 + 0.1 * t + 10 * np.sin(2 * np.pi * t / 7) + np.convolve(rng.normal(0, 3, T + 6), np.ones(7) / 7, "valid") * 3
y = 20 + 0.8 * other + rng.normal(0, 3, T); y[t0:] += 6                    # the event adds 6 a day
naive = y[t0:].mean() - y[:t0].mean()
fit = sm.OLS(y[:t0], sm.add_constant(other[:t0])).fit()
gap = y[t0:] - fit.predict(sm.add_constant(other[t0:]))
print(f"after minus before           {naive:5.1f}    (includes the trend)")
print(f"after minus projection       {gap.mean():5.1f}    truth 6.0")
fake = y[60:t0] - sm.OLS(y[:60], sm.add_constant(other[:60])).fit().predict(sm.add_constant(other[60:t0]))
print(f"placebo date, day 60         {fake.mean():5.1f}    should be near 0")
