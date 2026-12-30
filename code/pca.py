import numpy as np
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
rng = np.random.default_rng(151); n = 2000

# Six columns that really come from two hidden habits: how much people shop, and how price-sensitive they are
shop, thrift = rng.normal(size=(2, n)); e = lambda: rng.normal(0, .5, n)
cols = ["orders", "sessions", "spend", "coupons", "sale items", "price sorts"]
X = np.c_[shop + e(), shop + e(), shop - .4 * thrift + e(), thrift + e(), thrift + e(), .8 * thrift + e()]
p = PCA().fit(StandardScaler().fit_transform(X))
print("share of variance:", np.round(p.explained_variance_ratio_, 2))
print(f"{'':12}{'PC1':>7}{'PC2':>7}")
for c, a, b in zip(cols, *p.components_[:2]): print(f"{c:12}{a:7.2f}{b:7.2f}")
