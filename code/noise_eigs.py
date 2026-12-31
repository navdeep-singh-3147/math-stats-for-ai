import numpy as np
rng = np.random.default_rng(199); N = 100
print("Independent stocks: every true eigenvalue is exactly 1")
print("days   smallest   largest   limits from the formula")
for T in (150, 500, 5000):
    e = np.linalg.eigvalsh(np.corrcoef(rng.normal(size=(T, N)).T)); q = np.sqrt(N / T)
    print(f"{T:5} {e[0]:9.2f} {e[-1]:9.2f}      {(1 - q)**2:.2f} to {(1 + q)**2:.2f}")

# minimum-risk portfolios: what the data promises, and what you get on new days
print("\ndays   promised risk   real risk   real risk after shrinking   (equal weights 0.100)")
for T in (150, 500, 5000):
    out = []
    for _ in range(40):
        S = np.cov(rng.normal(size=(T, N)).T)
        f = lambda M: (w := np.linalg.solve(M, np.ones(N))) / w.sum()
        w, v = f(S), f(0.5 * S + 0.5 * np.eye(N) * np.trace(S) / N)
        out.append([np.sqrt(w @ S @ w), np.sqrt(w @ w), np.sqrt(v @ v)])      # the true covariance is the identity
    a = np.mean(out, 0); print(f"{T:5} {a[0]:12.3f} {a[1]:12.3f} {a[2]:18.3f}")
