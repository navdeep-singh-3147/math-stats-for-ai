import numpy as np
rng = np.random.default_rng(97)
stores = 200; n = np.round(np.exp(rng.uniform(np.log(30), np.log(30_000), stores))).astype(int)
truth = rng.beta(6, 114, stores); k = rng.binomial(n, truth); raw = k / n

# fit the Beta prior from the observed stores, by maximum likelihood
from scipy.optimize import minimize
from scipy.special import betaln
nll = lambda t: -np.sum(betaln(np.exp(t[0]) + k, np.exp(t[1]) + n - k) - betaln(*np.exp(t)))
a, b = np.exp(minimize(nll, [1.0, 4.0], method="Nelder-Mead").x)
pooled = (a + k) / (a + b + n)

rmse = lambda e: np.sqrt(np.mean((e - truth) ** 2)) * 100
print(f"learned prior: Beta({a:.1f}, {b:.0f})   truth: Beta(6, 114)")
print(f"typical error, in points:  raw rates {rmse(raw):.2f}   one average for all {rmse(k.sum() / n.sum()):.2f}   partial pooling {rmse(pooled):.2f}")
top = lambda e: np.argsort(-e)[:10]
print("visitors in the 'top 10' stores, median:  raw", int(np.median(n[top(raw)])), "  pooled", int(np.median(n[top(pooled)])))
print(f"true rate of the 'top 10', average:       raw {truth[top(raw)].mean():.1%}   pooled {truth[top(pooled)].mean():.1%}   best possible {np.sort(truth)[-10:].mean():.1%}")
