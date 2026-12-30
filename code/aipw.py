import numpy as np
from sklearn.linear_model import LinearRegression, LogisticRegression
rng = np.random.default_rng(113)

def run(n=4000):
    x = rng.normal(size=(n, 2))
    e = 1 / (1 + np.exp(-(0.8 * x[:, 0] + 0.6 * (x[:, 1] ** 2 - 1)))); t = rng.random(n) < e
    y = 2.0 * t + 1.5 * x[:, 0] + x[:, 1] ** 2 - x[:, 1] + rng.normal(size=n)         # the outcome bends in x2
    raw = y[t].mean() - y[~t].mean()
    good_y, bad_y = np.c_[x, x ** 2], x
    good_e, bad_e = np.c_[x, x ** 2], x
    def aipw(Fy, Fe):
        m1 = LinearRegression().fit(Fy[t], y[t]).predict(Fy); m0 = LinearRegression().fit(Fy[~t], y[~t]).predict(Fy)
        p = LogisticRegression(C=1e6).fit(Fe, t).predict_proba(Fe)[:, 1]
        return (m1 - m0).mean(), (t * y / p).mean() - (~t * y / (1 - p)).mean(), (m1 - m0 + t * (y - m1) / p - ~t * (y - m0) / (1 - p)).mean()
    (o1, w1, d1), (o2, _, d2), (_, w3, d3) = aipw(good_y, good_e), aipw(bad_y, good_e), aipw(good_y, bad_e)
    _, _, d4 = aipw(bad_y, bad_e)
    return raw, o1, o2, w1, w3, d1, d2, d3, d4
r = np.array([run() for _ in range(300)]).mean(0)
print("true effect 2.00     raw difference %.2f" % r[0])
print("outcome model        right %.2f   wrong %.2f" % (r[1], r[2]))
print("weighting            right %.2f   wrong %.2f" % (r[3], r[4]))
print("doubly robust        both right %.2f   outcome wrong %.2f   weights wrong %.2f   both wrong %.2f" % tuple(r[5:]))
