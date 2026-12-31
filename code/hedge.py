import numpy as np
from bs import bs
from scipy.stats import norm
rng = np.random.default_rng(197); n, days, T, implied = 20_000, 63, 0.25, 0.20
print("\nBuy a 3-month call at 20% volatility, hedge every day. Average profit, and its spread:")
for real in (0.15, 0.20, 0.25):
    S = np.full(n, 100.0); cash = np.full(n, -bs(100, 100, T, implied)); pos = np.zeros(n); dt = T / days
    for i in range(days):
        left = T - i * dt; d = norm.cdf((np.log(S / 100) + implied**2 / 2 * left) / (implied * np.sqrt(left)))
        cash += (d - pos) * S; pos = d                                   # hold minus delta shares
        S *= np.exp(-real**2 / 2 * dt + real * np.sqrt(dt) * rng.normal(size=n))
    pnl = cash - pos * S + np.maximum(S - 100, 0)
    print(f"  the stock really moves at {real:.0%}: {pnl.mean():+.2f}  (sd {pnl.std():.2f})    vega x difference = {(bs(100, 100, T, real) - bs(100, 100, T, implied)):+.2f}")
