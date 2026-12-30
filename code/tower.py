import numpy as np
rng = np.random.default_rng(3)
M = 400_000

N = rng.poisson(5, M)                         # orders per customer: mean 5, variance 5
mean, sd = 900, 400                           # size of each order
total = N * mean + sd * np.sqrt(N) * rng.normal(size=M)

within  = 5 * sd**2                           # E[N] * sigma^2
between = 5 * mean**2                         # Var(N) * mu^2
print("mean      formula", 5 * mean, "  simulated", round(total.mean()))
print("std dev   formula", round((within + between) ** 0.5), "  simulated", round(total.std()))
print(f"share of variance from HOW MANY orders: {between / (within + between):.0%}")
