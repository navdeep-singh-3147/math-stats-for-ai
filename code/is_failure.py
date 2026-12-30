import numpy as np
from scipy import stats
rng = np.random.default_rng(137); n = 10_000
target = stats.t(3)                                              # heavy tails; true E[X^2] = 3
def est(q, draw):
    x = draw(); w = target.pdf(x) / q.pdf(x)
    return np.mean(w * x ** 2), w.sum() ** 2 / (w ** 2).sum()
for name, q in {"proposal N(0,1), light tails": stats.norm(0, 1), "proposal t with 2 df, heavy": stats.t(2)}.items():
    r = np.array([est(q, lambda: q.rvs(n, random_state=rng)) for _ in range(200)])
    print(f"{name:30} median estimate {np.median(r[:, 0]):.2f}   middle 90%: {np.quantile(r[:, 0], .05):.2f} to {np.quantile(r[:, 0], .95):.2f}   smallest effective n {r[:, 1].min():,.0f}")
