import numpy as np, pandas as pd, statsmodels.formula.api as smf
rng = np.random.default_rng(163); n = 40_000
d = pd.DataFrame({"layout": rng.integers(0, 2, n), "price": rng.integers(0, 2, n)})
p = np.array([[.10, .11], [.12, .16]])[d.layout, d.price]
d["bought"] = (rng.random(n) < p).astype(float)
m = smf.ols("bought ~ layout * price", d).fit(cov_type="HC3")
for k, name in {"layout": "layout, with OLD price display", "price": "price display, with OLD layout", "layout:price": "extra when both are new"}.items():
    lo, hi = m.conf_int().loc[k]
    print(f"{name:34} {m.params[k]*100:+.1f} points   95% {lo*100:+.1f} to {hi*100:+.1f}")
print("\nconversion by cell:\n", (d.groupby(["layout", "price"]).bought.mean() * 100).round(1).unstack().to_string())
