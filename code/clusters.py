import numpy as np
from sklearn.cluster import KMeans
from sklearn.mixture import GaussianMixture
from sklearn.metrics import silhouette_score
rng = np.random.default_rng(157)
real = np.r_[rng.normal([0, 0], 1, (300, 2)), rng.normal([6, 0], 1, (300, 2)), rng.normal([3, 5], 1, (300, 2))]
blob = rng.normal(0, 2, (900, 2))                                       # no groups at all
print("k         " + "".join(f"{k:8}" for k in range(2, 7)))
for name, X in {"3 groups": real, "no groups": blob}.items():
    print(f"{name:10}" + "".join(f"{silhouette_score(X, KMeans(k, n_init=5, random_state=0).fit_predict(X)):8.2f}" for k in range(2, 7)))
bic = {k: GaussianMixture(k, random_state=0, n_init=3).fit(blob).bic(blob) for k in range(1, 5)}
print("best number of groups for the shapeless data, by mixture BIC:", min(bic, key=bic.get))
