eb: Statistics · 8 of 11
title: Several variables at once
lead: Real data has many columns that move together. This page covers the covariance matrix, the multivariate normal, distance that respects correlation, PCA, and clustering, each with an example small enough to follow by hand.
meta: Runnable: pca.py, mahal.py, clusters.py
---
## The question behind this page

A health app has a user who is 1.9 m tall and weighs 50 kg. Neither number is strange. Together they are. If you check each column separately, you miss this. Methods that look at the columns *together* find it.

## The covariance matrix

For two variables, one number describes how they move together. For many, put all the pairs in a table.

```text Example: height, weight and age of a group
            Height    Weight     Age
Height         64        48        4
Weight         48       100       15
Age             4        15      144

Diagonal       variances: height sd = 8 cm, weight sd = 10 kg, age sd = 12 years
Off-diagonal   covariances, the same above and below
Correlation of height and weight = 48 / (8 x 10) = 0.60
Correlation of height and age    = 4 / (8 x 12)  = 0.04
```

**What is it for?** It answers any question about a combination of the variables. If you build a score $w_1x_1 + w_2x_2 + \dots$, its variance is $w^\top\Sigma w$.

```text Example: the risk of a portfolio of two stocks
Stock A: sd 20%.   Stock B: sd 30%.   Correlation 0.2.   Put half your money in each.
Variance = 0.5² x 0.20² + 0.5² x 0.30² + 2 x 0.5 x 0.5 x (0.2 x 0.20 x 0.30)
         = 0.0100 + 0.0225 + 0.0060 = 0.0385
sd       = 19.6%      lower than EITHER stock alone, although B is much riskier
```

This is diversification in one line. The last term is what matters. If the correlation were 1, the sd would be 25%.

## The multivariate normal

Picture a hill seen from above. The contour lines are ellipses. If the variables are unrelated, the ellipses are lined up with the axes. If they are correlated, the ellipses tilt.

Three facts make this distribution easy to work with:

1. **Any single variable** on its own is normal.
2. **Any weighted sum** is normal.
3. **Fix some variables**, and the rest are still normal, with a mean that shifts in a straight line. That is linear regression.

## Distance that respects correlation

Ordinary distance treats all directions alike. The **Mahalanobis distance** counts in standard deviations, and takes the tilt of the ellipse into account:

$$D^2 = (x - \mu)^\top\Sigma^{-1}(x - \mu)$$

```text Example: height and weight, both in standard deviations, correlation 0.8
Formula for two standardised variables:   D² = (a² - 2ρab + b²) / (1 - ρ²)

Person 1:  +2 tall, +2 heavy      (4 - 6.4 + 4) / 0.36  = 4.4       D = 2.1     a large person
Person 2:  +2 tall, -2 heavy      (4 + 6.4 + 4) / 0.36  = 40        D = 6.3     almost impossible
Both are 2 sd from average in each column. Only one is strange.
```

For normal data, $D^2$ follows a chi-square distribution with as many degrees of freedom as there are columns. So you can set an honest alarm threshold.

```python mahal.py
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
```

The busy hour and the stuck process have the same CPU, 2 standard deviations high. In a busy hour traffic is high too, so it is fine. High CPU with *low* traffic breaks the pattern.

## PCA: fewer columns, most of the information

**Principal component analysis** finds the direction in which the data is most spread out, then the next most spread-out direction at a right angle to it, and so on. Often a few directions carry nearly everything.

:::flow PCA step by step. Click a box.
n a b 15 20 140 60 | Standardise | same scale | Subtract the mean and divide by the standard deviation. Otherwise a column in rupees drowns one in years.
n b b 175 20 140 60 | Covariance | how they move | On standardised data this is the correlation matrix.
n c a 335 20 140 60 | Eigenvectors | main directions | Directions that the matrix only stretches and does not turn. The eigenvalue is the variance along that direction.
n d t 495 20 140 60 | Keep the top few | e.g. 90% | Sort by eigenvalue and keep enough to cover most of the variance.
n e t 655 20 100 60 | Project | new columns | Each row's new values are dot products with the kept directions.
e a b
e b c
e c d
e d e
:::

```text Example: two standardised columns with correlation 0.8, by hand
Correlation matrix   [1.0  0.8]
                     [0.8  1.0]
Direction 1: (1, 1)/√2.    Matrix x (1,1) = (1.8, 1.8) = 1.8 x (1,1)       variance 1.8
Direction 2: (1,-1)/√2.    Matrix x (1,-1) = (0.2,-0.2) = 0.2 x (1,-1)     variance 0.2
Total variance 2.0.   Direction 1 alone keeps 1.8/2 = 90%.
Reading: direction 1 is "overall size", and direction 2 is "the difference between the two".
```

```python pca.py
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
```

Two components keep 86% of the information in six columns, because only two habits lie behind them. Read the weights to see what each stands for. PC1 sets keen shoppers (positive) against bargain hunters (negative). PC2 is positive everywhere: overall activity. Notice that PCA found the right *number* of habits, but mixed the two of them together. It looks for directions of spread, not for tidy meanings. If you need components that are easy to name, **factor analysis** with rotation is made for that.

**When not to use it.** The new columns are mixtures, so they are hard to explain to a business. PCA looks for *spread*, not for what predicts your target, and a small direction can be the useful one. And it finds only straight-line structure.

### PCA and SVD are the same thing

The **singular value decomposition** writes the centred data as $X = UDV^\top$. The columns of $V$ are the principal directions, and $D^2/(n-1)$ the variances. Software uses SVD, because it is more accurate and does not need to build the covariance matrix. The same decomposition, keeping only the largest values, gives low-rank approximations such as recommender factors and LoRA adapters.

## Clustering

### K-means, by hand

```text Example: ages 20, 22, 25, 60, 64.   Two clusters, starting centres 20 and 25
Round 1   nearest to 20: {20, 22}        nearest to 25: {25, 60, 64}      centres become 21 and 49.7
Round 2   nearest to 21: {20, 22, 25}    nearest to 49.7: {60, 64}        centres become 22.3 and 62
Round 3   nothing changes. Done.
```

It repeats two steps: assign each point to the nearest centre, and move each centre to the average of its points. The total squared distance falls at every round, so it always stops, sometimes at a poor answer. Run it from several starts.

**How many clusters?** The error always falls when you add clusters, so look for the point where the improvement slows, or use the **silhouette**: for each point, compare the distance to its own cluster with the distance to the next one. Above 0.5 is a clear structure. Above all, ask whether the clusters lead to different actions.

```python clusters.py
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
```

K-means will happily cut a shapeless cloud into five "segments". A clustering algorithm always returns clusters, whether they exist or not. The mixture model can answer "one group", because it can be compared with $k = 1$.

| Method | Assumes | Use when |
|---|---|---|
| K-means | Round groups of similar size | Quick, large data |
| Gaussian mixture | Ellipses; gives probabilities of membership | Overlapping groups |
| DBSCAN | Dense regions separated by gaps | Odd shapes, outliers |
| Hierarchical | A tree of merges | Small data, when you want to see the levels |

## The curse of dimensionality

With many columns, everything becomes far from everything else.

```text Example: how close is "near"?
Points spread evenly in a box. How wide must a small box be to hold 1% of them?
1 column      0.01               1% of the range
2 columns     0.01^(1/2)       = 10%
10 columns    0.01^(1/10)      = 63%
100 columns   0.01^(1/100)     = 95%      "nearby" now covers almost the whole range
```

That is why nearest-neighbour methods struggle with many raw columns, and why embeddings work: they place real data on a much smaller set of meaningful directions.

:::say Say it in the interview: "explain PCA to a business person"
"Imagine describing customers with thirty numbers, many of which say almost the same thing: orders, visits, minutes in the app. PCA finds a few summary scores that keep most of the differences between customers. The first might be 'how active they are', and the second 'how price-sensitive'. It makes data easier to plot and removes repetition. The cost is that each score is a mixture of the original columns, so I would use it for exploration or as input to a model, not for a report where people need to act on a specific number."
:::

## Traps

- **Forgetting to standardise** before PCA, k-means or any distance.
- **Reading a covariance matrix as causes.** It describes how things move together, and nothing more.
- **Computing PCA on all the data before splitting** into train and test. The test set leaks in.
- **Estimating a large covariance matrix from few rows.** With 100 columns and 80 rows it cannot be inverted. Use shrinkage such as Ledoit-Wolf.

## Practice

:::qa [Multivariate|1] Two stocks each have a standard deviation of 10%. You hold half of each. What is the portfolio's standard deviation at correlation 1, 0 and −1?
Variance is $0.25(0.01) + 0.25(0.01) + 0.5\rho(0.01) = 0.005(1+\rho)$. So 10%, 7.1% and 0%. Diversification helps as long as the correlation is below 1.
:::

:::qa [Multivariate|2] Can this be a correlation matrix: A-B 0.9, B-C 0.9, A-C 0?
No. If A is very close to B, and B to C, then A and C cannot be unrelated. The smallest possible A-C correlation is $0.81 - 0.19 = 0.62$. A valid matrix must have no negative eigenvalues, otherwise some portfolio would have negative variance.
:::

:::qa [Multivariate|2] The first principal component explains 95% of the variance. Is one column enough?
Not always. Check that the data was standardised, because one column with large units can produce 95% by itself. And variance is not relevance: the remaining 5% may hold exactly what predicts your target.
:::

:::qa [Multivariate|2] Your clustering gives five customer segments. How do you check that they are real?
Refit on a different random half and compare the assignments: stable segments survive. Compare with a single-group model. Check that the segments differ on columns you did *not* use for clustering, such as later churn. Then ask whether anyone would treat them differently.
:::

:::qa [Multivariate|3] Why does the inverse of the covariance matrix appear in the multivariate normal, and what do its zeros mean?
The inverse, called the **precision matrix**, undoes scale and correlation, so that distance is measured in standard deviations along the ellipse. A zero in position $(i,j)$ means that variables $i$ and $j$ are independent *given all the others*. A zero in the covariance matrix itself means that they are independent, ignoring the others. This is the basis of graphical models: draw a line only where the precision is not zero.
:::

:::keys Key takeaways
- The covariance matrix gives the variance of any combination.
- Look at columns together: Mahalanobis distance finds odd combinations.
- PCA keeps the directions of largest spread. Standardise first.
- Clustering always returns clusters. Prove that they exist.
:::

## References

1. scikit-learn. [Decomposition](https://scikit-learn.org/stable/modules/decomposition.html) and [Clustering](https://scikit-learn.org/stable/modules/clustering.html) user guides. The methods used in the code above.
