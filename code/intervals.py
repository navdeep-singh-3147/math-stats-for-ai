import numpy as np
from scipy import stats
rng = np.random.default_rng(8)

def wald(k, n):
    p = k / n; e = 1.96 * np.sqrt(p * (1 - p) / n); return p - e, p + e
def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z*z/n
    c = (p + z*z/(2*n)) / d; e = z * np.sqrt(p*(1-p)/n + z*z/(4*n*n)) / d
    return max(0.0, c - e), min(1.0, c + e)

show = lambda t: f"{t[0]:7.2%} to {t[1]:6.2%}"
for k, n in [(0, 20), (2, 40), (500, 10000)]:
    print(f"{k:>3}/{n:<6} Wald {show(wald(k, n))}    Wilson {show(wilson(k, n))}")

# Bootstrap: median and p95 of order values, and a ratio metric (revenue per session)
n = 1500
sessions = rng.poisson(6, n) + 1
revenue = sessions * rng.lognormal(3, 1.0, n)
def boot(metric, reps=4000):
    vals = [metric(rng.integers(0, n, n)) for _ in range(reps)]     # resample USERS
    return np.percentile(vals, [2.5, 97.5])
everyone = np.arange(n)
for name, m in {"median revenue per user": lambda i: np.median(revenue[i]),
                "95th percentile":         lambda i: np.percentile(revenue[i], 95),
                "revenue per session":     lambda i: revenue[i].sum() / sessions[i].sum()}.items():
    lo, hi = boot(m)
    print(f"{name:25} {m(everyone):7.1f}   95% interval {lo:6.1f} to {hi:6.1f}")
