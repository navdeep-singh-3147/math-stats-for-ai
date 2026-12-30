import numpy as np
rng = np.random.default_rng(0)

# 1. empty partitions: 1000 customers into 1000 shards
sims = [1000 - len(np.unique(rng.integers(0, 1000, 1000))) for _ in range(4000)]
print("empty shards      formula", round(1000 * 0.999**1000, 1), " simulated", round(np.mean(sims), 1))

# 2. people who get their own hat back (100 people)
sims = [np.sum(rng.permutation(100) == np.arange(100)) for _ in range(20000)]
print("own hat           formula 1.0   simulated", round(np.mean(sims), 2))

# 3. runs in 20 fair flips: 1 + one for each place where the coin changes
flips = rng.integers(0, 2, (50000, 20))
print("runs in 20 flips  formula", 1 + 19 * 0.5, " simulated", round(1 + np.mean(np.sum(flips[:, 1:] != flips[:, :-1], axis=1)), 2))

# 4. distinct types seen after 100 draws from 50 equally likely types
sims = [len(np.unique(rng.integers(0, 50, 100))) for _ in range(20000)]
print("types seen        formula", round(50 * (1 - 0.98**100), 2), " simulated", round(np.mean(sims), 2))
