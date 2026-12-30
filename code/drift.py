import numpy as np
from scipy import stats
rng = np.random.default_rng(47)
def psi(ref, new, bins=10):
    q = np.quantile(ref, np.linspace(0, 1, bins + 1)[1:-1])
    e, a = (np.bincount(np.searchsorted(q, x), minlength=bins) / len(x) + 1e-6 for x in (ref, new))
    return np.sum((a - e) * np.log(a / e))
ref = rng.normal(0, 1, 100_000)
for label, x in {"no change": rng.normal(0, 1, 100_000), "mean + 0.03 sd": rng.normal(.03, 1, 100_000),
                 "mean + 0.6 sd": rng.normal(.6, 1, 100_000)}.items():
    print(f"{label:16} KS p-value {stats.ks_2samp(ref, x).pvalue:8.1e}   PSI {psi(ref, x):.3f}")
