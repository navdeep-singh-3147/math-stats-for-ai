import numpy as np
from scipy import stats
rng = np.random.default_rng(67)

k, n = 9, 200                                                   # 9 conversions from 200 visitors
def log_post(p):                                                # prior Beta(6, 114), constant ignored
    return -np.inf if not 0 < p < 1 else (6 - 1 + k) * np.log(p) + (114 - 1 + n - k) * np.log(1 - p)

def run(step, x=0.2, N=40_000):
    out = np.empty(N); acc = 0; lp = log_post(x)
    for i in range(N):
        y = x + rng.normal(0, step); ly = log_post(y)
        if np.log(rng.random()) < ly - lp: x, lp, acc = y, ly, acc + 1
        out[i] = x                                              # record even when we stayed
    return out[2000:], acc / N                                  # drop the warm-up

exact = stats.beta(6 + k, 114 + n - k)
print(f"exact      mean {exact.mean():.4f}   95% {exact.ppf(.025):.4f} to {exact.ppf(.975):.4f}")
for step in (0.0005, 0.03, 1.0):
    s, acc = run(step); r = np.corrcoef(s[:-1], s[1:])[0, 1]
    print(f"step {step:<6} mean {s.mean():.4f}   95% {np.quantile(s, .025):.4f} to {np.quantile(s, .975):.4f}   accepted {acc:4.0%}   lag-1 autocorrelation {r:.3f}")
