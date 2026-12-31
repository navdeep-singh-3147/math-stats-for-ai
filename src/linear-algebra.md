eb: Trading firms · 7 of 12
title: Linear algebra for quant interviews
lead: Researcher interviews return to the same few ideas: projection, rank, eigenvalues, and which matrices can be a covariance. Each one here is tied to regression or a portfolio, so that you can explain it and not only state it.
meta: Runnable: noise_eigs.py
---
## The question behind this page

"You have 500 stocks and 250 days of returns. You estimate the covariance matrix and look for the safest portfolio. What goes wrong?" You need rank to see that the matrix cannot be inverted, and eigenvalues to see why the computer finds a portfolio with no risk at all. It has fooled itself.

If vectors and matrices are new to you, read [The maths you need first](#math-basics). For PCA itself, see [Several variables](#multivariate).

## A matrix is an action

Multiplying by a matrix moves vectors: it stretches, turns or flattens them. Most facts become obvious if you ask what the action does.

| Term | What it asks | Example |
|---|---|---|
| **Rank** | How many independent directions are left after the action? | A table with one duplicated column loses one |
| **Null space** | Which inputs are sent to zero? | A portfolio whose return is always zero |
| **Determinant** | By how much does volume change? | 0 means flattened: it cannot be undone |
| **Trace** | The sum of the diagonal | Equals the sum of the eigenvalues |
| **Inverse** | The action that undoes it | Exists only if nothing was flattened |

```text Rank by looking
[1 2]      the second row is 2 x the first           rank 1, determinant 1x4 - 2x2 = 0, no inverse
[2 4]
Null space: (2, -1), because 1x2 + 2x(-1) = 0
```

## Projection: regression as a shadow

Your outcome $y$ is one arrow in a space with as many dimensions as you have rows. The predictions you can make with the columns of $X$ form a flat surface in that space. Least squares picks the point on the surface closest to $y$: its **shadow**.

The shortest line from $y$ to the surface meets it at a right angle. So the residual is at right angles to every column of $X$:

$$X^\top(y - X\hat\beta) = 0 \quad\Rightarrow\quad \hat\beta = (X^\top X)^{-1}X^\top y$$

That is the whole derivation of least squares, without calculus.

```text With two rows and one column, by hand
x = (1, 2),   y = (3, 4)
slope        = (1x3 + 2x4) / (1² + 2²) = 11/5 = 2.2
prediction   = (2.2, 4.4)          residual = (0.8, -0.4)
right angle? = 1 x 0.8 + 2 x (-0.4) = 0      yes
```

The matrix $H = X(X^\top X)^{-1}X^\top$ makes the shadow, and is called the **hat matrix**. Projecting twice changes nothing: $H^2 = H$. Its eigenvalues are only 0 and 1, and its trace is the number of columns. So the residuals have $n - k$ free directions left, which is where the $n - k$ in the variance estimate comes from.

:::note Three ways to derive least squares
**Calculus:** set the slope of the squared error to zero. **Geometry:** the residual is at right angles to the columns. **Statistics:** maximum likelihood with normal errors. Interviewers like to hear "and here is another way to see it".
:::

## Eigenvalues: the directions that only stretch

For most vectors, a matrix changes the direction. For a few, it only stretches: $Av = \lambda v$. Those are the **eigenvectors**, and the stretch $\lambda$ is the **eigenvalue**.

```text By hand, for a 2 x 2 matrix
A = [4 1]     trace       = 4 + 5         = 9      the SUM of the eigenvalues
    [2 5]     determinant = 4x5 - 1x2     = 18     their PRODUCT
Two numbers with sum 9 and product 18:   3 and 6
Check 6:  A(1, 2) = (4 + 2, 2 + 10) = (6, 12) = 6 x (1, 2)       yes
```

**Symmetric matrices**, such as every covariance matrix, are especially tidy. All eigenvalues are real, and the eigenvectors are at right angles. So any such matrix is "turn, stretch, turn back": $A = Q\Lambda Q^\top$.

**What are they for?**

- **Powers.** $A^{100}$ uses $\lambda^{100}$. The largest one wins. That is why a Markov chain settles.
- **Risk.** For a covariance matrix, each eigenvalue is the variance of one independent source of risk.
- **Speed.** Gradient descent is slow if the largest eigenvalue is much larger than the smallest. Their ratio is the **condition number**.

## Which matrices can be a covariance?

A covariance matrix must give every portfolio a variance of zero or more: $w^\top\Sigma w \ge 0$ for all $w$. Such a matrix is **positive semi-definite**, and it is the same as saying that no eigenvalue is negative.

```text Three assets, every pair with correlation -0.6. Possible?
Hold one of each:   variance = 3 x 1 + 6 x (-0.6) = -0.6       negative: impossible
General rule for n assets with equal correlation:
eigenvalues         1 + (n-1)rho   once,   and   1 - rho   (n-1) times
so                  rho >= -1/(n-1)      for n = 3:  -0.5
In words: three people cannot all strongly disagree with each other.
```

**How to check a 3 by 3 matrix quickly:** the determinant $1 + 2abc - a^2 - b^2 - c^2$ must not be negative, for correlations $a, b, c$.

## Too many columns, too little data

Back to the 500 stocks and 250 days. The estimated covariance matrix has rank at most 249. So at least 251 independent portfolios had *exactly* zero variance in your data. An optimiser finds them, and reports a portfolio without risk. Next month it has plenty.

Even with enough data, noise spreads the eigenvalues. For pure noise with $N$ columns and $T$ rows, they fall between two known limits:

$$\lambda_\pm = \left(1 \pm \sqrt{N/T}\right)^2$$

```python noise_eigs.py
import numpy as np
rng = np.random.default_rng(199); N = 100
print("Independent stocks: every true eigenvalue is exactly 1")
print("days   smallest   largest   limits from the formula")
for T in (150, 500, 5000):
    e = np.linalg.eigvalsh(np.corrcoef(rng.normal(size=(T, N)).T)); q = np.sqrt(N / T)
    print(f"{T:5} {e[0]:9.2f} {e[-1]:9.2f}      {(1 - q)**2:.2f} to {(1 + q)**2:.2f}")

# minimum-risk portfolios: what the data promises, and what you get on new days
print("\ndays   promised risk   real risk   real risk after shrinking   (equal weights 0.100)")
for T in (150, 500, 5000):
    out = []
    for _ in range(40):
        S = np.cov(rng.normal(size=(T, N)).T)
        f = lambda M: (w := np.linalg.solve(M, np.ones(N))) / w.sum()
        w, v = f(S), f(0.5 * S + 0.5 * np.eye(N) * np.trace(S) / N)
        out.append([np.sqrt(w @ S @ w), np.sqrt(w @ w), np.sqrt(v @ v)])      # the true covariance is the identity
    a = np.mean(out, 0); print(f"{T:5} {a[0]:12.3f} {a[1]:12.3f} {a[2]:18.3f}")
```

With 150 days, the data shows some portfolios that look almost free of risk. They are noise. The "best" portfolio promises a third of the risk that it really has, and it does worse than simply holding equal amounts. **Shrinking** the matrix towards a simple one repairs most of the damage.

## Computing it properly

- **Never invert to solve.** Use `solve(A, b)`. It is faster and more accurate.
- **For regression, use QR or SVD.** Building $X^\top X$ squares the condition number, so you lose twice as many digits.
- **Order matters.** For $A$ of size 1000×2, $B$ of 2×1000 and a vector $v$, $(AB)v$ takes about 3 million multiplications, and $A(Bv)$ only 4,000.
- **Adding one row does not need a new fit.** The Sherman-Morrison formula updates the inverse directly. It is what makes online regression fast.

```text Structure saves work: multiply by (D + u uᵀ), with D diagonal, for a vector v of size n
Naive:       build an n x n matrix              n² steps
Structured:  D v  +  u (uᵀ v)                   about 3n steps
For n = 10,000: 100 million steps against 30,000
```

Citadel candidates report a question about multiplying very large matrices by using their structure [[1]].

## Slopes of matrix expressions

| Expression | Its slope with respect to $x$ | Like, for numbers |
|---|---|---|
| $a^\top x$ | $a$ | $ax \to a$ |
| $x^\top A x$ (symmetric $A$) | $2Ax$ | $ax^2 \to 2ax$ |
| $\lVert Ax - b\rVert^2$ | $2A^\top(Ax - b)$ | $(ax-b)^2 \to 2a(ax-b)$ |

```text The safest portfolio, by calculus
Make wᵀ S w small, with weights that add to 1.   (S is the covariance matrix)
Slope of  wᵀ S w - c(sum of w - 1)  is  2 S w - c·1 = 0
so  w is proportional to  S⁻¹ 1
Two independent assets with variances 1 and 4:   weights proportional to 1 and 1/4,  so 80% and 20%
```

:::say Say it in the interview: "explain linear regression to me, geometrically"
"My data gives me a vector y with one entry per row. All the predictions I could make are combinations of the columns of X, which is a flat subspace. Least squares takes the closest point in that subspace, so it projects y onto it. The residual is then perpendicular to every column, which gives the normal equations directly. It also explains a lot of behaviour: adding a column can only make the subspace bigger, so R-squared never falls. If two columns are nearly parallel, the projection is still fine, but its coordinates are unstable. That is multicollinearity: good predictions, bad coefficients."
:::

## Traps

- **"Zero determinant means small numbers."** It means flattened. A matrix with tiny entries can be perfectly fine, so look at the condition number.
- **Forgetting that $AB \ne BA$.** Turning and then stretching is different from stretching and then turning.
- **Treating the sample covariance as the truth** in an optimiser.
- **Mixing up eigenvalues and singular values.** They agree for positive semi-definite matrices, and not in general.

## Practice

:::qa [Linear algebra|1] The matrix is $2 \times 2$ with trace 5 and determinant 6. What are the eigenvalues? And of its inverse?
2 and 3, from sum 5 and product 6. The inverse has $1/2$ and $1/3$.
:::

:::qa [Linear algebra|1] $H$ is a projection matrix, so $H^2 = H$. What can its eigenvalues be?
If $Hv = \lambda v$, then $H^2v = \lambda^2v = \lambda v$. So $\lambda^2 = \lambda$, which gives 0 or 1.
:::

:::qa [Linear algebra|2] You add a column of pure noise to a regression. What happens to $R^2$, to the other coefficients, and to predictions on new data?
$R^2$ rises a little or stays the same, because the subspace got bigger. The other coefficients move slightly, since the noise is not exactly at right angles to the other columns in your sample. Predictions on new data get slightly worse.
:::

:::qa [Linear algebra|2] The correlation of A and B is 0.9, and of B and C is 0.5. What range is possible for A and C?
$0.9 \times 0.5 \pm \sqrt{(1 - 0.81)(1 - 0.25)} = 0.45 \pm 0.377$. So from 0.07 to 0.83. Outside it, the determinant would be negative.
:::

:::qa [Linear algebra|2] All $n$ stocks have variance 1 and pairwise correlation $\rho$. What are the eigenvalues, and what does the largest one mean?
$1 + (n-1)\rho$ once, for the direction in which all stocks move together, and $1 - \rho$ for the other $n - 1$. The large one is the market. With 100 stocks and $\rho = 0.3$ it is 30.7, so 31% of all variance lies in one direction.
:::

:::qa [Linear algebra|2] If $\Sigma$ is a covariance matrix, how do you generate correlated normal values from independent ones?
Find $L$ with $LL^\top = \Sigma$ (the Cholesky factor), draw independent $z$, and use $Lz$. Its covariance is $L\,I\,L^\top = \Sigma$. For two variables: $x = z_1$ and $y = \rho z_1 + \sqrt{1 - \rho^2}\,z_2$.
:::

:::qa [Linear algebra|3] Regress $y$ on $x_1$ and $x_2$ together. Can both t-statistics be small while the F-test is very strong?
Yes, if $x_1$ and $x_2$ are nearly the same. Together they explain $y$ well, so $F$ is large. Neither adds much once the other is present, so each t is small. Geometrically: the plane is well placed, but it is unclear how to divide the shadow between two almost parallel directions.
:::

:::qa [Linear algebra|3] What does ridge regression do to the eigenvalues of $X^\top X$?
It adds $\lambda$ to each one. In the direction with eigenvalue $d$, the coefficient is multiplied by $\frac{d}{d + \lambda}$. Directions with a lot of data are hardly touched, and those with little are shrunk almost to zero. And the smallest eigenvalue is now at least $\lambda$, so the inverse always exists.
:::

:::keys Key takeaways
- Regression is a projection. The residual is perpendicular to the columns.
- Trace is the sum of the eigenvalues, and the determinant their product.
- A covariance matrix has no negative eigenvalue. Equal correlations: $\rho \ge -\frac{1}{n-1}$.
- More columns than rows: some portfolios look free of risk, and are not. Shrink.
:::

## References

1. Aced. [Quant researcher interview guide](https://www.aced.io/blog/quant-researcher-interview-guide). Lists linear algebra questions by firm, including least squares written as an optimisation with constraints.
2. NumPy. [Linear algebra](https://numpy.org/doc/stable/reference/routines.linalg.html). The functions used above.
