import numpy as np
from sklearn.metrics import roc_auc_score, brier_score_loss, log_loss
from scipy.optimize import minimize_scalar
rng = np.random.default_rng(43)
sig = lambda z: 1 / (1 + np.exp(-z))

true_logit = rng.normal(-1, 1.2, 40_000)
y = rng.random(40_000) < sig(true_logit)
raw = 2.5 * true_logit                                  # ranks perfectly, far too confident

def ece(p, y, bins=10):
    b = np.minimum((p * bins).astype(int), bins - 1)
    return sum(abs(p[b == k].mean() - y[b == k].mean()) * np.mean(b == k) for k in range(bins) if np.any(b == k))
def report(name, p): print(f"{name:20} AUC {roc_auc_score(y[V], p):.3f}   Brier {brier_score_loss(y[V], p):.3f}   log loss {log_loss(y[V], p):.3f}   ECE {ece(p, y[V]):.3f}")

C, V = slice(0, 10_000), slice(10_000, None)            # calibration set, test set
T = minimize_scalar(lambda t: log_loss(y[C], sig(raw[C] / t)), bounds=(.1, 10), method="bounded").x
report("overconfident", sig(raw[V]))
report(f"temperature T={T:.2f}", sig(raw[V] / T))
