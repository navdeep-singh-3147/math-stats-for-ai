import numpy as np
from itertools import product
dice = list(product(range(1, 7), repeat=2))
ask = 7.2

# The other side has seen die 1 and buys when their own fair value beats our ask
buys = [(a, b) for a, b in dice if a + 3.5 > ask]
print("they buy when die 1 is", sorted({a for a, _ in buys}))
print("fair value after an informed buy     ", np.mean([a + b for a, b in buys]))

# A mix: with chance q they are informed, otherwise they buy half the time at random
for q in (0.0, 0.3, 0.7, 1.0):
    w = np.array([q * (a + 3.5 > ask) + (1 - q) * 0.5 for a, b in dice]); s = np.array([a + b for a, b in dice])
    print(f"informed with chance {q:.1f}: P(buy) = {w.mean():.2f}, new fair value = {(w * s).sum() / w.sum():.2f}, our expected profit on the sale = {ask - (w * s).sum() / w.sum():+.2f}")
