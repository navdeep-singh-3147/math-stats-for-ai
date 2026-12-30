import numpy as np
from scipy import stats
rng = np.random.default_rng(1)

hours = 200_000
steady  = rng.poisson(4, hours)
rate    = rng.gamma(shape=2, scale=2, size=hours)        # rate varies by hour, average 4
bursty  = rng.poisson(rate)                              # this mixture is a negative binomial

for name, x in [("steady rate", steady), ("varying rate", bursty)]:
    print(f"{name:13} mean {x.mean():.2f}  variance {x.var():5.2f}  P(10 or more) {np.mean(x >= 10):.4f}")
print(f"Poisson formula, P(10 or more) = {stats.poisson.sf(9, 4):.4f}")
