import numpy as np
rng = np.random.default_rng(79)
truth, n, reps, B = np.exp(0.5), 40, 1500, 999
hit = dict.fromkeys(["normal +/- 1.96 SE", "percentile bootstrap", "bootstrap-t"], 0)
for _ in range(reps):
    x = rng.lognormal(0, 1, n); m, se = x.mean(), x.std(ddof=1) / np.sqrt(n)
    s = x[rng.integers(0, n, (B, n))]; ms = s.mean(1); t = (ms - m) / (s.std(1, ddof=1) / np.sqrt(n))
    q = np.percentile(ms, [2.5, 97.5]); tq = np.percentile(t, [2.5, 97.5])
    hit["normal +/- 1.96 SE"]   += abs(m - truth) <= 1.96 * se
    hit["percentile bootstrap"] += q[0] <= truth <= q[1]
    hit["bootstrap-t"]          += m - tq[1] * se <= truth <= m - tq[0] * se
for k, v in hit.items(): print(f"{k:22} covers the truth {v / reps:.1%}  (want 95%)")
