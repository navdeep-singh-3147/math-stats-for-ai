import numpy as np
from scipy import stats
rng = np.random.default_rng(149)

# Server metrics: CPU %, requests/s and latency normally rise together
S = np.array([[100, 180, 24], [180, 400, 40], [24, 40, 9.0]]); mu = np.array([50, 200, 30.0])
normal = rng.multivariate_normal(mu, S, 5000)
m, P = normal.mean(0), np.linalg.inv(np.cov(normal.T))
limit = stats.chi2.ppf(0.999, df=3)                                # 1 false alarm in 1,000

for name, x in {"busy hour": [70, 240, 36], "stuck process": [70, 170, 30]}.items():
    x = np.array(x, float); d2 = (x - m) @ P @ (x - m)
    z = np.abs(x - m) / normal.std(0)
    print(f"{name:14} largest single z = {z.max():.1f}   D^2 = {d2:5.1f}   alarm above {limit:.1f}: {'ALARM' if d2 > limit else 'ok'}")
