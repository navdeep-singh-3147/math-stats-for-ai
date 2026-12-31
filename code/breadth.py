import numpy as np
rng = np.random.default_rng(227); days, stocks, ic = 252 * 40, 200, 0.02
def sharpe(common):
    market = rng.normal(size=(days, 1)); r = common**.5 * market + (1 - common)**.5 * rng.normal(size=(days, stocks))
    noise = common**.5 * rng.normal(size=(days, 1)) + (1 - common)**.5 * rng.normal(size=(days, stocks))
    signal = ic * r + (1 - ic**2)**.5 * noise                               # correlation with the return = ic
    pnl = (signal * r).mean(1); neutral = ((signal - signal.mean(1, keepdims=True)) * r).mean(1)
    return [x.mean() / x.std() * 252**.5 for x in (pnl, neutral)]
print(f"rule of thumb, 200 independent bets a day: {ic * (200 * 252)**.5:.1f}")
for c in (0.0, 0.3):
    a, b = sharpe(c); print(f"returns and signals share {c:.0%} of their variance: Sharpe {a:.1f}, after removing the market bet {b:.1f}")
