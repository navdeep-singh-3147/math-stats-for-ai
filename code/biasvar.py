import numpy as np
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
rng = np.random.default_rng(41)
f = lambda x: np.sin(3 * x) + 0.5 * x
grid = np.linspace(0, 3, 60)[:, None]; noise = 0.4

def decompose(make, reps=120, n=150):
    P = []
    for _ in range(reps):
        x = rng.uniform(0, 3, (n, 1)); y = f(x[:, 0]) + rng.normal(0, noise, n)
        P.append(make().fit(x, y).predict(grid))
    P = np.array(P); b2 = np.mean((P.mean(0) - f(grid[:, 0])) ** 2); v = np.mean(P.var(0))
    return b2, v, b2 + v + noise ** 2

print(f"{'model':28}{'bias^2':>8}{'variance':>10}{'expected error':>16}")
for name, m in {"tree, depth 1": lambda: DecisionTreeRegressor(max_depth=1),
                "tree, depth 4": lambda: DecisionTreeRegressor(max_depth=4),
                "tree, unlimited depth": lambda: DecisionTreeRegressor(),
                "forest of 100 deep trees": lambda: RandomForestRegressor(100, n_jobs=-1)}.items():
    print(f"{name:28}" + "{:8.3f}{:10.3f}{:16.3f}".format(*decompose(m)))
