import numpy as np, statsmodels.api as sm
rng = np.random.default_rng(167); n = 3000
seats = rng.gamma(2, 1, n); onboard = rng.integers(0, 2, n); months = rng.integers(1, 13, n)
hidden = rng.gamma(1.2, 1 / 1.2, n)                                      # differences we never recorded
tickets = rng.poisson(np.exp(0.2 + 0.2 * seats - 0.25 * onboard) * months * hidden)

X = sm.add_constant(np.c_[seats, onboard]); off = np.log(months)
pois = sm.GLM(tickets, X, family=sm.families.Poisson(), offset=off).fit()
rob  = sm.GLM(tickets, X, family=sm.families.Poisson(), offset=off).fit(cov_type="HC1")
nb   = sm.NegativeBinomial(tickets, X, offset=off).fit(disp=0)
print(f"spread check, should be near 1: {pois.pearson_chi2 / pois.df_resid:.1f}")
print(f"{'effect of onboarding (truth -22%)':36}{'estimate':>9}{'95% interval':>20}")
for name, m in {"Poisson": pois, "Poisson, robust errors": rob, "negative binomial": nb}.items():
    lo, hi = np.exp(np.asarray(m.conf_int())[2]) - 1
    print(f"{name:36}{np.exp(m.params[2]) - 1:9.0%}{lo:+13.0%} to {hi:+.0%}")
