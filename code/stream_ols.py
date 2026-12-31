import numpy as np
rng = np.random.default_rng(241); n = 200_000
X = np.c_[np.ones(n), rng.normal(size=(n, 3))]; y = X @ [1, 2, 0, -1] + rng.normal(size=n)
A, b = np.zeros((4, 4)), np.zeros(4)
for i in range(0, n, 10_000):                                    # one block at a time
    x, t = X[i:i + 10_000], y[i:i + 10_000]; A += x.T @ x; b += x.T @ t
print("in blocks", np.linalg.solve(A, b).round(3), "  all at once", np.linalg.lstsq(X, y, rcond=None)[0].round(3))
