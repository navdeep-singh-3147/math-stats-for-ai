import numpy as np
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.preprocessing import StandardScaler
rng = np.random.default_rng(21)

def draw(n):
    a = rng.normal(size=n); b = a + rng.normal(0, .1, n); c = rng.normal(size=n)     # b is nearly a copy of a
    return np.c_[a, b, c], 1.0 * a + 1.0 * b + 0.5 * c + rng.normal(0, 1, n)

for name, m in {"OLS": LinearRegression(), "ridge": Ridge(alpha=5), "lasso": Lasso(alpha=.1)}.items():
    C = []
    for _ in range(500):
        X, y = draw(60); C.append(m.fit(StandardScaler().fit_transform(X), y).coef_)
    C = np.array(C)
    print(f"{name:6} mean coefs {np.round(C.mean(0), 2)}   spread {np.round(C.std(0), 2)}   exactly zero {np.round(np.mean(C == 0, 0), 2)}")
X, _ = draw(5000)
r2 = LinearRegression().fit(X[:, [1, 2]], X[:, 0]).score(X[:, [1, 2]], X[:, 0])
print(f"VIF of the first predictor: {1 / (1 - r2):.0f}")
