import numpy as np
from math import comb, log
rng = np.random.default_rng(251); n = 400_000
deck = np.argsort(rng.random((60_000, 52)), 1) < 26
print("1. red neighbours      ", (deck[:, 1:] & deck[:, :-1]).sum(1).mean().round(2), " answer 12.5")
aces = np.argsort(rng.random((60_000, 52)), 1) < 4
print("3. cards until 4 aces  ", (52 - aces[:, ::-1].argmax(1)).mean().round(2), " answer 42.4")
z = rng.normal(size=(n, 3)); pos = z[:, 0] > 0
print("9. largest if positive ", (z.argmax(1) == 0)[pos].mean().round(3), " answer", round(7 / 12, 3))
red = rng.integers(0, 101, n); a = rng.random(n) < red / 100; b = rng.random(n) < (red - 1) / 99
print("11. second red         ", b[a].mean().round(3), " answer 0.667")
print("19. angle              ", (z[:, 0] > 2 * z[:, 1])[z[:, 1] > 0].mean().round(3), " answer 0.148")
c = rng.random(n); long = np.maximum(c, 1 - c); d = rng.random(n) * long
print("20. triangle           ", (np.maximum(d, long - d) < 0.5).mean().round(3), " answer", round(2 * log(2) - 1, 3))
money = np.ones(5)
for i, g in enumerate(rng.random((5, 52)).argsort(1) < 26):
    r = b_ = 26
    for x in g:
        bet = (r - b_) / (r + b_); money[i] *= 1 + bet if x else 1 - bet; r, b_ = r - x, b_ - (not x)
print("30. final money        ", money.round(3), " answer", round(2**52 / comb(52, 26), 3))
N = rng.integers(1, 7, n); tot = (rng.integers(1, 7, (n, 6)) * (np.arange(6) < N[:, None])).sum(1)
print("35. mean and variance  ", tot.mean().round(2), tot.var().round(1), " answer 12.25 and 45.9")
