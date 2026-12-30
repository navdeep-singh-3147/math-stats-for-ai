import numpy as np
rng = np.random.default_rng(17)

def one_test(n=5000, effect=0.10):
    habit = rng.gamma(2, 1, 2 * n)                       # how active each user is
    x = rng.poisson(3 * habit)                           # orders in the month before
    arm = rng.integers(0, 2, 2 * n)
    y = rng.poisson(1.5 * habit * (1 + effect * 0.35 * arm))
    theta = np.cov(x, y)[0, 1] / x.var(ddof=1)
    y2 = y - theta * (x - x.mean())
    out = []
    for v in (y, y2):
        a, b = v[arm == 0], v[arm == 1]
        se = np.sqrt(a.var(ddof=1)/len(a) + b.var(ddof=1)/len(b)); d = b.mean() - a.mean()
        out += [d, abs(d / se) > 1.96, se]
    return out + [np.corrcoef(x, y)[0, 1]]

r = np.mean([one_test() for _ in range(1500)], axis=0)
null = np.mean([one_test(effect=0) for _ in range(1500)], axis=0)
print(f"correlation before/after        {r[6]:.2f}")
print(f"plain : estimate {r[0]:.4f}  SE {r[2]:.4f}  power {r[1]:.0%}   false alarms {null[1]:.1%}")
print(f"CUPED : estimate {r[3]:.4f}  SE {r[5]:.4f}  power {r[4]:.0%}   false alarms {null[4]:.1%}")
print(f"variance reduction              {1 - (r[5]/r[2])**2:.0%}   (theory: rho squared = {r[6]**2:.0%})")
