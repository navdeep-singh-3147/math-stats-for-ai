import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(2)

# Session lengths in minutes, gamma distributed. No closed form for the shape.
x = rng.gamma(shape=2.5, scale=4.0, size=800)

from scipy.special import gammaln
def nll(t):
    k, s = np.exp(t)                                    # exp keeps both positive
    return -np.sum((k - 1) * np.log(x) - x / s - gammaln(k) - k * np.log(s))

fit = minimize(nll, x0=[0.0, 0.0])
k, s = np.exp(fit.x)
from statsmodels.tools.numdiff import approx_hess
cov = np.linalg.inv(approx_hess(fit.x, nll))            # inverse of the observed Fisher information
se = np.sqrt(np.diag(cov)) * np.exp(fit.x)     # delta method: back to the original scale
print(f"shape {k:.2f} +/- {1.96*se[0]:.2f}   scale {s:.2f} +/- {1.96*se[1]:.2f}   (truth 2.50, 4.00)")

# Why divide by n-1: average of both versions over many samples of size 5, true variance 9
v = np.var(rng.normal(0, 3, (200_000, 5)), axis=1)
print(f"divide by n: {v.mean():.2f}    divide by n-1: {(v * 5 / 4).mean():.2f}    truth 9")
