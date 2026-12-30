import numpy as np
rng = np.random.default_rng(73); n, rho = 2_000_000, 0.5
L = np.array([[1, 0], [rho, np.sqrt(1 - rho**2)]])
z = rng.normal(size=(n, 2)) @ L.T
t = (rng.normal(size=(n, 2)) @ L.T) / np.sqrt(rng.chisquare(3, n) / 3)[:, None]     # one shared shock per row
for name, x in (("normal", z), ("t, 3 degrees of freedom", t)):
    q = np.quantile(x, 0.99, axis=0); both = np.mean((x > q).all(axis=1))
    rank = np.corrcoef(x.argsort(0).argsort(0).T)[0, 1]
    print(f"{name:25} rank correlation {rank:.2f}   P(second in its worst 1% | first is) = {both / 0.01:.0%}")
