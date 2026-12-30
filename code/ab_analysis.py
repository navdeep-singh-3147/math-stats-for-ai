import numpy as np
from scipy import stats
rng = np.random.default_rng(36)
n = 122_500

# Each user has their own ordering habit. Carts fall, completion rises.
habit = rng.gamma(0.45, 1/0.45, 2 * n)
arm = rng.integers(0, 2, 2 * n)
carts = rng.poisson(np.where(arm, 1.82, 2.00) * habit)
orders = rng.binomial(carts, np.where(arm, 0.677, 0.600))
margin = orders * 62 + (orders > 0) * rng.normal(0, 40, 2 * n)

nA, nB = np.sum(arm == 0), np.sum(arm == 1)
print("SRM check: p =", round(stats.chisquare([nA, nB]).pvalue, 3))

def compare(name, x):
    a, b = x[arm == 0], x[arm == 1]
    d = b.mean() - a.mean(); se = np.sqrt(a.var(ddof=1)/len(a) + b.var(ddof=1)/len(b))
    base = a.mean(); p = 2 * stats.norm.sf(abs(d / se))
    print(f"{name:24}{base:8.3f} ->{b.mean():8.3f}   {d/base:+6.2%}  [{(d-1.96*se)/base:+.2%}, {(d+1.96*se)/base:+.2%}]   p {('= %.4f' % p) if p >= 1e-4 else '< 0.0001'}")

compare("orders per user (primary)", orders)
compare("margin per user (guard)", margin)
compare("carts per user (diag)", carts)
for a in (0, 1):
    print(f"   completion, arm {'AB'[a]}: {orders[arm == a].sum() / carts[arm == a].sum():.1%}")
