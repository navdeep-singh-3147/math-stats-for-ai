import numpy as np, statsmodels.api as sm
rng = np.random.default_rng(9)
n = 3000
holiday  = rng.random(n) < 0.15
discount = 5 + 10 * holiday + rng.normal(0, 3, n)                   # percent off
sales    = 200 + 2.0 * discount + 60 * holiday + rng.normal(0, 4 + 1.5 * np.abs(discount), n)

short = sm.OLS(sales, sm.add_constant(discount)).fit()
full  = sm.OLS(sales, sm.add_constant(np.c_[discount, holiday])).fit()
robust = full.get_robustcov_results("HC3")
print(f"true effect of 1 point of discount        2.00")
print(f"leaving out holidays                      {short.params[1]:.2f}")
print(f"controlling for holidays                  {full.params[1]:.2f}   SE {full.bse[1]:.3f}, robust SE {robust.bse[1]:.3f}")

# The bias formula, exactly: beta_z * slope of z on x
delta = np.polyfit(discount, holiday.astype(float), 1)[0]
print(f"predicted by the formula                  {full.params[1] + full.params[2] * delta:.2f}")

# Clustered data: 40 stores x 50 days, a store-level predictor with NO effect
reject = {"plain": 0, "clustered": 0}
for _ in range(400):
    store = np.repeat(np.arange(40), 50)
    x = rng.normal(size=40)[store]; y = rng.normal(size=40)[store] + rng.normal(size=2000)
    m = sm.OLS(y, sm.add_constant(x))
    reject["plain"]     += m.fit().pvalues[1] < .05
    reject["clustered"] += m.fit(cov_type="cluster", cov_kwds={"groups": store}).pvalues[1] < .05
print("false alarm rate, should be 5%:", {k: f"{v/400:.0%}" for k, v in reject.items()})
