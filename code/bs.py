import numpy as np
from scipy.stats import norm
def bs(S, K, T, vol, r=0.0, kind="call"):
    d1 = (np.log(S / K) + (r + vol**2 / 2) * T) / (vol * np.sqrt(T)); d2 = d1 - vol * np.sqrt(T); s = 1 if kind == "call" else -1
    return s * (S * norm.cdf(s * d1) - K * np.exp(-r * T) * norm.cdf(s * d2))
S, T, vol = 100, 0.25, 0.20
print("exact", round(bs(S, 100, T, vol), 3), "  shortcut", 0.4 * S * vol * T**0.5)
print("parity check, C - P for strike 95:", round(bs(S, 95, T, vol) - bs(S, 95, T, vol, kind='put'), 3))

# the same price as an average over simulated final prices
rng = np.random.default_rng(193); z = rng.normal(size=2_000_000)
end = S * np.exp(-vol**2 / 2 * T + vol * T**0.5 * z)
print("simulation", round(np.maximum(end - 100, 0).mean(), 3))
h = 0.01
print("strike   price   delta   gamma    vega(1 point)   theta(1 day)")
for K in (90, 100, 110):
    p = bs(S, K, T, vol); d = (bs(S + h, K, T, vol) - bs(S - h, K, T, vol)) / (2 * h); g = (bs(S + h, K, T, vol) - 2 * p + bs(S - h, K, T, vol)) / h**2
    print(f"{K:6} {p:7.2f} {d:7.2f} {g:7.3f} {bs(S, K, T, vol + .01) - p:12.3f} {bs(S, K, T - 1/365, vol) - p:15.3f}")
