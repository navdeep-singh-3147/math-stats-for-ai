import numpy as np, statsmodels.api as sm
rng = np.random.default_rng(173); n = 40_000
t = rng.integers(0, 2, n)
buys = rng.random(n) < np.where(t, 0.066, 0.060)                        # the change brings in more buyers...
size = np.exp(rng.normal(np.where(t, 6.95, 7.00), 0.8, n))              # ...who spend slightly less
spend = buys * size
X = sm.add_constant(t)
a = sm.GLM(buys.astype(float), X, family=sm.families.Poisson()).fit(cov_type="HC1")
b = sm.GLM(spend[buys], X[buys], family=sm.families.Gamma(sm.families.links.Log())).fit(cov_type="HC1")
c = sm.GLM(spend, X, family=sm.families.Poisson()).fit(cov_type="HC1")
for name, m in {"whether they buy": a, "how much, if they buy": b, "spend per user, both together": c}.items():
    lo, hi = np.exp(m.conf_int()[1]) - 1
    print(f"{name:32}{np.exp(m.params[1]) - 1:+7.1%}   95% {lo:+.1%} to {hi:+.1%}")
