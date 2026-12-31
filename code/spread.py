import numpy as np
rng = np.random.default_rng(191); n = 400_000
dice = rng.integers(1, 7, (n, 5)); true = dice.sum(1)
for share in (0.2, 0.6):
    informed = rng.random(n) < share
    # an informed trader has seen two dice; the others have a noisy opinion around the fair value
    view = np.where(informed, dice[:, :2].sum(1) + 10.5, 17.5 + rng.normal(0, 2.0, n))
    print(f"\n{share:.0%} of traders are informed")
    print("half-width   trades   profit per trade   profit per 100 visitors")
    for h in (0.5, 1, 1.5, 2, 3, 4):
        buy, sell = view > 17.5 + h, view < 17.5 - h
        pnl = np.where(buy, 17.5 + h - true, 0) + np.where(sell, true - (17.5 - h), 0)
        print(f"{h:7.1f} {np.mean(buy | sell):11.0%} {pnl.sum() / (buy | sell).sum():14.2f} {100 * pnl.mean():20.0f}")
