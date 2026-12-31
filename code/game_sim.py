import numpy as np
# Roll until the total is at least 20. What is the average final total?
rng = np.random.default_rng(233); n = 400_000
rolls = rng.integers(1, 7, (n, 20)).cumsum(1)               # 20 rolls are always enough
first = (rolls >= 20).argmax(1); final = rolls[np.arange(n), first]
print(f"simulated {final.mean():.3f} +/- {1.96 * final.std() / n**.5:.3f}")
