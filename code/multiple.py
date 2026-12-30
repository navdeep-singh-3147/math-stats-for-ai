import numpy as np
from scipy import stats
from statsmodels.stats.multitest import multipletests
rng = np.random.default_rng(4)

m, real, reps = 100, 15, 2000                      # 100 metrics, 15 truly change
out = {k: [0, 0, 0] for k in ("none", "bonferroni", "holm", "fdr_bh")}
for _ in range(reps):
    z = rng.normal(size=m); z[:real] += 3.0         # true effects are 3 standard errors
    p = 2 * stats.norm.sf(abs(z))
    for k in out:
        rej = p < .05 if k == "none" else multipletests(p, .05, method=k)[0]
        false = rej[real:].sum()
        out[k][0] += false > 0; out[k][1] += false / max(1, rej.sum()); out[k][2] += rej[:real].sum()
print(f"{'method':12}{'any false alarm':>17}{'false share':>13}{'real ones found':>17}")
for k, (a, b, c) in out.items():
    print(f"{k:12}{a/reps:17.0%}{b/reps:13.1%}{c/reps:12.1f} of {real}")
