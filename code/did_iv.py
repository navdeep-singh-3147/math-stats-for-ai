import numpy as np
rng = np.random.default_rng(37)
n = 100_000

# Randomly emailed users are nudged toward an online course. Motivation is never observed.
motiv = rng.normal(size=n)
email = rng.integers(0, 2, n)
took  = (motiv + 0.8 * email + rng.normal(size=n) > 1).astype(float)
sales = 3.0 * took + 2.0 * motiv + rng.normal(0, 2, n)

naive = sales[took == 1].mean() - sales[took == 0].mean()
itt   = sales[email == 1].mean() - sales[email == 0].mean()
first = took[email == 1].mean() - took[email == 0].mean()
print(f"true effect of the course             3.00")
print(f"takers minus non-takers               {naive:.2f}   motivation mixed in")
print(f"effect of being EMAILED (ITT)         {itt:.2f}")
print(f"share moved by the email              {first:.2f}")
print(f"instrumental estimate, ITT / share    {itt / first:.2f}")
