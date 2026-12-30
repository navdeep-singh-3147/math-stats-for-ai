eb: Statistics · 9 of 11
title: Linear and logistic regression
lead: The model interviewers use to test depth. What least squares does, what each assumption buys you, how to read coefficients aloud, how to diagnose problems, and what changes for logistic regression and regularisation.
meta: Runnable: ols.py, collinear.py | 1 simulator
---
## The question behind this page

"What are the assumptions of linear regression?" Reciting a list of five earns little. The strong answer says what breaks when each one fails, because some failures ruin the coefficients and others only ruin the error bars.

## What least squares does

The model is $y = \beta_0 + \beta_1 x_1 + \dots + \beta_k x_k + \varepsilon$. **Ordinary least squares** (OLS) picks coefficients that minimise the sum of squared residuals. A **residual** is actual minus predicted.

$$\hat\beta = (X^\top X)^{-1}X^\top y \qquad\qquad \text{one variable: } \hat\beta_1 = \frac{\mathrm{Cov}(x,y)}{\mathrm{Var}(x)} = r\,\frac{s_y}{s_x}$$

```text Example: fit a line by hand
Ad spend x (₹ thousand):  1, 2, 3, 4, 5        mean 3
Orders y:                 12, 15, 21, 22, 30   mean 20

x - 3:    -2, -1, 0, 1, 2            squares sum to 10
y - 20:   -8, -5, 1, 2, 10
products: 16, 5, 0, 2, 20            sum to 43

slope      = 43 / 10 = 4.3 orders per ₹1,000
intercept  = 20 - 4.3 x 3 = 7.1
Prediction at x = 6: 32.9    (outside the data, so treat with care)
```

Geometrically, OLS drops a perpendicular from $y$ onto the space spanned by the columns of $X$. That is why residuals are uncorrelated with every predictor, and why adding a predictor can never lower $R^2$.

### Reading coefficients aloud

- **Level-level:** "one more ₹1,000 of spend goes with 4.3 more orders, holding the other variables fixed".
- **Log-level** ($\ln y$ on $x$): a unit of $x$ goes with about a $100\beta$% change in $y$. Exactly, $e^\beta - 1$.
- **Log-log:** a 1% change in $x$ goes with a $\beta$% change in $y$. This is an elasticity, and the standard form for price and demand.
- **Dummy variable:** the average difference from the left-out category.
- **Interaction** $x \times d$: how much the slope of $x$ differs when $d = 1$.

Say "goes with", not "causes", unless the variable was randomised.

## The assumptions, and what breaks

:::flow Two groups of assumptions. The top row protects the coefficients, the bottom row the error bars.
n a r 15 15 170 74 | Linearity | right shape in x | Fails: the coefficients describe a poor average line. Look for curves in the residual plot. Fix with transformations, splines or interactions.
n b r 205 15 170 74 | No omitted cause | errors unrelated; to x | Fails: coefficients are biased, and more data does not help. This is the serious one. Fix with design, controls or causal methods.
n c r 395 15 170 74 | x measured well | little noise in x | Fails: slopes shrink toward zero (attenuation). Fix with better measurement or several measures.
n d r 585 15 160 74 | Not collinear | x's distinct | Perfect overlap: no unique answer. Near overlap: unstable coefficients with large errors, although predictions remain fine.
n e a 15 120 170 74 | Independence | rows not linked | Fails: error bars too small. Fix by clustering standard errors by user or store, or use mixed models.
n f a 205 120 170 74 | Equal variance | same spread; everywhere | Fails (heteroscedasticity): error bars wrong. Fix with robust (HC) standard errors, weights or a log.
n g bx 395 120 170 74 | Normal errors | only for small n | Matters for small-sample tests and prediction intervals. The central limit theorem covers coefficients in large samples.
n h t 585 120 160 74 | Result | BLUE | With the others in place, OLS has the smallest variance among linear unbiased estimators: the Gauss-Markov theorem. It needs no normality.
:::

**BLUE** means best linear unbiased estimator. Note what is *not* assumed: that $y$ is normal, or that predictors are normal. Only the errors matter, and only for small samples.

### Omitted variable bias, with its sign

$$\text{bias in } \hat\beta_x = \beta_z \times \delta \qquad \delta = \text{slope of } z \text{ on } x$$

If you regress sales on discounts and leave out holidays, both $\beta_z$ (holidays raise sales) and $\delta$ (discounts are more common in holidays) are positive, so the effect of discounts is **overstated**. Being able to give the direction of the bias is a mark of seniority.

```python ols.py
import numpy as np, statsmodels.api as sm
rng = np.random.default_rng(9)
n = 3000
holiday  = rng.random(n) < 0.15
discount = 5 + 10 * holiday + rng.normal(0, 3, n)                   # percent off
sales    = 200 + 2.0 * discount + 60 * holiday + rng.normal(0, 4 + 1.5 * np.abs(discount), n)

short = sm.OLS(sales, sm.add_constant(discount)).fit()
full  = sm.OLS(sales, sm.add_constant(np.c_[discount, holiday])).fit()
robust = full.get_robustcov_results("HC3")
print(f"true effect of 1 point of discount        2.00")
print(f"leaving out holidays                      {short.params[1]:.2f}")
print(f"controlling for holidays                  {full.params[1]:.2f}   SE {full.bse[1]:.3f}, robust SE {robust.bse[1]:.3f}")

# The bias formula, exactly: beta_z * slope of z on x
delta = np.polyfit(discount, holiday.astype(float), 1)[0]
print(f"predicted by the formula                  {full.params[1] + full.params[2] * delta:.2f}")

# Clustered data: 40 stores x 50 days, a store-level predictor with NO effect
reject = {"plain": 0, "clustered": 0}
for _ in range(400):
    store = np.repeat(np.arange(40), 50)
    x = rng.normal(size=40)[store]; y = rng.normal(size=40)[store] + rng.normal(size=2000)
    m = sm.OLS(y, sm.add_constant(x))
    reject["plain"]     += m.fit().pvalues[1] < .05
    reject["clustered"] += m.fit(cov_type="cluster", cov_kwds={"groups": store}).pvalues[1] < .05
print("false alarm rate, should be 5%:", {k: f"{v/400:.0%}" for k, v in reject.items()})
```

The last line is worth remembering. Ignoring that rows come from the same store raises the false alarm rate from about 5% to well over half.

## Diagnostics: four plots, one minute

| Plot | Healthy | Problem it reveals |
|---|---|---|
| Residuals against fitted values | A flat, even cloud | A curve: missing shape. A funnel: unequal variance |
| Q-Q plot of residuals | A straight line | Heavy tails, outliers |
| Residuals over time | No pattern | Autocorrelation, drift |
| Leverage against residuals | No point far out in both | One point steering the fit |

An unusual $x$ gives a point **leverage**. An unusual $y$ gives it a large residual. Only both together make it **influential**, which Cook's distance measures.

:::sim leverSim | Simulator · One point against the line | move x and y
:::

Set $x = 5.5$ and move $y$ up and down: the slope hardly changes. Now set $x = 20$ and do it again.

### R-squared

The share of variance explained by the model. It always rises when you add variables, so use **adjusted** $R^2$ or out-of-sample error for comparison. A low $R^2$ can accompany a valuable, precisely measured effect (one person's purchases are mostly unpredictable), and a high $R^2$ can come from two series that both trend upward.

## Multicollinearity

When predictors move together, the model cannot tell which deserves credit. Coefficients become large, unstable and may flip sign, while predictions stay fine. The **variance inflation factor** is $1/(1 - R_j^2)$, where $R_j^2$ comes from predicting $x_j$ from the others. Above 5 to 10, look closely.

```python collinear.py
import numpy as np
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.preprocessing import StandardScaler
rng = np.random.default_rng(21)

def draw(n):
    a = rng.normal(size=n); b = a + rng.normal(0, .1, n); c = rng.normal(size=n)     # b is nearly a copy of a
    return np.c_[a, b, c], 1.0 * a + 1.0 * b + 0.5 * c + rng.normal(0, 1, n)

for name, m in {"OLS": LinearRegression(), "ridge": Ridge(alpha=5), "lasso": Lasso(alpha=.1)}.items():
    C = []
    for _ in range(500):
        X, y = draw(60); C.append(m.fit(StandardScaler().fit_transform(X), y).coef_)
    C = np.array(C)
    print(f"{name:6} mean coefs {np.round(C.mean(0), 2)}   spread {np.round(C.std(0), 2)}   exactly zero {np.round(np.mean(C == 0, 0), 2)}")
X, _ = draw(5000)
r2 = LinearRegression().fit(X[:, [1, 2]], X[:, 0]).score(X[:, [1, 2]], X[:, 0])
print(f"VIF of the first predictor: {1 / (1 - r2):.0f}")
```

OLS is right on average, but any single fit is erratic. Ridge splits the credit evenly between the twins. Lasso drops one of the twins in about half of the fits, and *which* one it drops is close to arbitrary.

## Regularisation

| | Ridge (L2) | Lasso (L1) |
|---|---|---|
| Penalty | $\lambda\sum\beta_j^2$ | $\lambda\sum\lvert\beta_j\rvert$ |
| Effect | Shrinks all, none to exactly zero | Sets some to exactly zero |
| Bayesian view | Normal prior | Laplace prior |
| Good when | Many small effects, correlated predictors | Few real effects, you want a short list |

**Why does lasso give zeros?** Picture the allowed region for two coefficients. For L1 it is a diamond with corners on the axes, and for L2 a circle. The best fit usually touches the diamond at a corner, where one coefficient is zero. In calculus terms, the L1 penalty pushes with constant force even near zero, while the L2 push fades away. **Elastic net** combines both. Always standardise predictors first, and choose $\lambda$ by cross-validation. Do not report ordinary p-values after lasso has picked the variables.

## Logistic regression

For yes/no outcomes, model the **log-odds** as a straight line:

$$\ln\frac{p}{1-p} = \beta_0 + \beta_1 x \qquad\Longleftrightarrow\qquad p = \frac{1}{1 + e^{-(\beta_0 + \beta_1 x)}}$$

A one-unit rise in $x$ multiplies the **odds** by $e^{\beta_1}$, whatever the starting point. The change in *probability* depends on where you start, and is largest near 50%.

```text Example: read a coefficient
Coefficient of "has used feature" on renewal = 0.70
Odds ratio = e^0.70 = 2.01: the odds of renewal double.

At a base of 50%:  odds 1    -> 2.01     probability 50% -> 66.8%   (+17 points)
At a base of 95%:  odds 19   -> 38.3     probability 95% -> 97.5%   (+2.5 points)

"Twice as likely to renew" is wrong. Doubling the odds is not doubling the probability.
```

It is fitted by maximum likelihood, which is the same as minimising cross-entropy. There is no closed form, but the loss is convex, so there is one minimum. Why not a straight line on 0/1 data? Predictions leave the 0 to 1 range and the variance is unequal by construction. A linear probability model with robust errors is still a respectable quick estimate of an average effect.

Both are cases of the **generalised linear model**: pick a distribution (normal, binomial, Poisson), a link (identity, logit, log), and a linear predictor. For counts, use Poisson regression with robust errors or a negative binomial, with an **offset** for exposure such as hours observed.

:::say Say it in the interview: "your coefficient has the wrong sign. Why?"
"Four candidates. Multicollinearity: two predictors carry the same information, so credit is split unstably. I'd check VIFs. An omitted confounder: for example, marketing spend looks harmful because we spend more when sales are weak. Then the sign is a real association but not a causal effect. A controlled mediator: I may have included something the variable works through. Or an error in the data, such as units or coding. I'd refit with and without the suspects, plot the raw relationship, and decide whether we need prediction or explanation, since the first only matters for explanation."
:::

## Worked by hand

### Finish the small example: is the slope real?

At the top of this page we fitted orders = 7.1 + 4.3 × spend to five points. Now measure how good the fit is.

| Spend | Orders | Predicted | Residual | Residual² |
|---|---|---|---|---|
| 1 | 12 | 11.4 | 0.6 | 0.36 |
| 2 | 15 | 15.7 | −0.7 | 0.49 |
| 3 | 21 | 20.0 | 1.0 | 1.00 |
| 4 | 22 | 24.3 | −2.3 | 5.29 |
| 5 | 30 | 28.6 | 1.4 | 1.96 |

:::walk
1. **Unexplained variation** (sum of the last column): 9.1.
2. **Total variation** (orders around their mean of 20): 64 + 25 + 1 + 4 + 100 = 194.
3. **R²** = 1 − 9.1/194 = 0.953. Spend explains 95% of the variation in orders.
4. **Typical miss**: √(9.1/3) = 1.74 orders. We divide by 5 − 2, because we estimated two numbers.
5. **Standard error of the slope**: 1.74/√10 = 0.551, where 10 is the sum of squares of spend.
6. **t-statistic**: 4.3/0.551 = 7.81 with 3 degrees of freedom, $p = 0.004$.
7. **Interval**: 4.3 ± 3.18 × 0.551 = 2.5 to 6.1 orders per ₹1,000.
:::

### How to read a regression table aloud

Here is typical software output for house prices, in ₹ lakh.

| | Coefficient | Std. error | t | p |
|---|---|---|---|---|
| Intercept | 12.0 | 5.0 | 2.4 | 0.018 |
| Area (100 sq ft) | 4.0 | 0.5 | 8.0 | <0.001 |
| Age (years) | −0.6 | 0.2 | −3.0 | 0.003 |
| Metro nearby (1 = yes) | 15.0 | 6.0 | 2.5 | 0.014 |
| Balcony (1 = yes) | 2.0 | 4.0 | 0.5 | 0.62 |

```text Reading each line
Area      For two homes of the same age, metro access and balcony, 100 sq ft more goes with ₹4 lakh more.
Age       Each extra year goes with ₹0.6 lakh less, other things equal.
Metro     Homes near a metro cost about ₹15 lakh more. Interval: 15 ± 12, so 3 to 27.
Balcony   No clear effect. It could be -6 to +10. That is "we cannot tell", not "balconies are worthless".

Predict: 1,000 sq ft, 10 years old, metro, no balcony
12 + 4 x 10 - 0.6 x 10 + 15 + 0 = ₹61 lakh
```

### Categories with more than two values

For the cities Mumbai, Delhi and Pune, make two columns, not three. Pune is the baseline.

| City | is_Mumbai | is_Delhi |
|---|---|---|
| Mumbai | 1 | 0 |
| Delhi | 0 | 1 |
| Pune | 0 | 0 |

If the coefficients are +30 and +18, Mumbai is ₹30 lakh above Pune, Delhi is ₹18 lakh above Pune, and Mumbai is ₹12 lakh above Delhi. A third column would add nothing, since it can be worked out from the other two, and the model would have no unique answer.

### "Holding other things fixed", shown with numbers

Coffee drinkers have more heart disease: 12% against 6%. But look inside.

| | Coffee | No coffee |
|---|---|---|
| **Smokers** | 15% (700 people) | 15% (100 people) |
| **Non-smokers** | 5% (300 people) | 5% (900 people) |

Within each row, coffee makes no difference. Coffee drinkers simply include more smokers. A regression with coffee *and* smoking gives coffee a coefficient of about zero. That is what "controlling for" does: it compares like with like.

## Going deeper

### Deriving OLS and its variance

Minimise $(y - X\beta)^\top(y - X\beta)$. The derivative is $-2X^\top(y - X\beta) = 0$, so $X^\top X\hat\beta = X^\top y$. This says the residual is perpendicular to every column of $X$. Substituting $y = X\beta + \varepsilon$:

$$\hat\beta = \beta + (X^\top X)^{-1}X^\top\varepsilon \qquad\Rightarrow\qquad \mathrm{Var}(\hat\beta) = \sigma^2(X^\top X)^{-1}$$

The first expression shows the bias condition: you need $E[X^\top\varepsilon] = 0$. The second needs equal, independent errors. If those fail, the variance is the **sandwich** $(X^\top X)^{-1}X^\top\Omega X(X^\top X)^{-1}$, which robust and clustered errors estimate.

For one coefficient the variance has a form worth knowing:

$$\mathrm{Var}(\hat\beta_j) = \frac{\sigma^2}{n\,\mathrm{Var}(x_j)}\cdot\frac{1}{1-R_j^2}$$

Four levers for precision: less noise, more rows, more spread in $x_j$, and less overlap with other predictors (the VIF). In an experiment you choose the spread. That is why you test prices far apart rather than close together.

### What noise in x does

If you observe $x^* = x + u$, the slope shrinks by the **reliability**: $\hat\beta \to \beta\,\frac{\sigma_x^2}{\sigma_x^2+\sigma_u^2}$. Noise in $y$ only widens error bars. Noise in $x$ biases the slope toward zero, and adding data does not help.

```text Example: "ad exposure barely matters"
True slope 2.0. Exposure is logged with error whose variance is half that of the true exposure.
Estimated slope = 2.0 x 1/(1 + 0.5) = 1.33
If a noisy CONTROL is the problem, you under-control: part of the confounding stays in your effect.
```

### Shapes: when a straight line will not do

- **Log** both sides for percentage relations. If you predict $\ln y$, then $e^{\hat y}$ estimates the *median* of $y$. For the mean, multiply by $e^{\hat\sigma^2/2}$ (or the average of $e^{\text{residual}}$).
- **Splines** bend smoothly at chosen points and behave better at the edges than polynomials.
- **Zeros in y?** $\ln(1+y)$ gives answers that depend on the units of $y$. Prefer Poisson regression with robust errors, which handles zeros and gives percentage effects.

### Fixed effects and random effects

Data with many rows per user: should each user have their own intercept?

| | Fixed effects | Random effects |
|---|---|---|
| Idea | A separate intercept for each user | Intercepts drawn from a distribution |
| Uses | Only changes *within* a user | Within and between |
| Protects against | Any confounder constant over time | Nothing extra; assumes intercepts are unrelated to $x$ |
| Cannot estimate | Effects of things that never change | – |
| Best for | Causal questions | Prediction, small groups (partial pooling) |

### Logistic regression: derivation and pitfalls

The log-likelihood is $\sum y_i\eta_i - \ln(1+e^{\eta_i})$ with $\eta = X\beta$. Its gradient is $X^\top(y - p)$, the same form as linear regression. The second derivative is $-X^\top W X$ with $W = p(1-p)$, always negative, so there is one peak. Newton's method on this is **iteratively reweighted least squares**.

:::walk
1. **Rare events** (0.1% positive): coefficients are fine, but the information is set by the number of *positives*. A rule of thumb is 10 to 20 positives per coefficient.
2. **Downsampling negatives** changes only the intercept. Correct it by adding $\ln(\text{fraction of negatives kept})$.
3. **Separation**: if a predictor divides the classes perfectly, its coefficient runs to infinity with a huge standard error. Use a penalty or Firth's method.
4. **Comparing coefficients between models** is unsafe, because the scale depends on what else is included. Compare marginal effects.
:::

```python downsample.py
import numpy as np, statsmodels.api as sm
rng = np.random.default_rng(101); n = 1_000_000
x = rng.normal(size=n); y = rng.random(n) < 1 / (1 + np.exp(-(-6 + 1.0 * x)))
keep = y | (rng.random(n) < 0.02)                                     # all positives, 2% of negatives
full = sm.Logit(y, sm.add_constant(x)).fit(disp=0); small = sm.Logit(y[keep], sm.add_constant(x[keep])).fit(disp=0)
print(f"all rows    {n:>9,}  intercept {full.params[0]:.2f}  slope {full.params[1]:.3f} (SE {full.bse[1]:.3f})")
print(f"downsampled {keep.sum():>9,}  intercept {small.params[0]:.2f}  slope {small.params[1]:.3f} (SE {small.bse[1]:.3f})")
print(f"corrected intercept: {small.params[0]:.2f} + ln(0.02) = {small.params[0] + np.log(0.02):.2f}")
```

About 2% of the rows give nearly the same slope and precision, because the information was in the positives.

### Ridge in one picture of numbers

Rotate the predictors to their principal components. OLS keeps each component in full. Ridge multiplies the component with variance $d_j^2$ by $\frac{d_j^2}{d_j^2+\lambda}$. Strong directions are kept, and weak, noisy ones are shrunk hard. The sum of those factors is the **effective degrees of freedom**, which falls smoothly from $k$ to 0 as $\lambda$ rises.

## Traps

- **"R² is 0.9 so the model is good."** Check it out of sample, and look for leakage.
- **Controlling for everything.** Adding a mediator or a collider creates bias. See [Causal inference](#causal).
- **Dropping insignificant variables one by one** and then reporting p-values as if you had not searched.
- **Forgetting the baseline category** for dummies. Including all of them plus an intercept is perfect collinearity.

## Practice

:::qa [Regression|1] What happens to the slope, $R^2$ and p-value if you change $x$ from metres to centimetres?
The slope is divided by 100. $R^2$, the t-statistic, the p-value and the predictions do not change. With ridge or lasso they *do* change, since the penalty depends on scale. That is why you standardise.
:::

:::qa [Regression|2] You regress y on x and get slope $b$. Then you regress x on y. Is the slope $1/b$?
No. The slopes are $r s_y/s_x$ and $r s_x/s_y$, and their product is $r^2$. It equals 1 only when all points lie on a line. The first minimises vertical errors, and the second horizontal ones.
:::

:::qa [Regression|2] You duplicate every row of the data. What happens?
Coefficients stay the same. Standard errors shrink by about $\sqrt2$, t-statistics grow by $\sqrt2$, and p-values fall, although there is no new information. This is what happens by accident when a join duplicates rows, and it is the extreme case of correlated observations.
:::

:::qa [Regression|2] When does the coefficient of $x_1$ not change if you add $x_2$?
When $x_2$ is uncorrelated with $x_1$ in the sample, or has no effect given $x_1$. In a randomised experiment, treatment is uncorrelated with every pre-experiment variable, so adding them leaves the estimate roughly the same and *reduces its error*. That is the idea behind CUPED.
:::

:::qa [Regression|3] What does "controlling for" mean mechanically?
By the Frisch-Waugh-Lovell theorem, the coefficient of $x_1$ in the full regression equals the slope you get from this procedure: regress $x_1$ on the other predictors and keep the residual, regress $y$ on the others and keep the residual, then regress the second residual on the first. So $\beta_1$ uses only the part of $x_1$ that the others cannot explain. If little is left, the estimate is noisy, which is collinearity.
:::

:::qa [Regression|3] You have more features than rows. What happens to OLS, and what do you do?
$X^\top X$ cannot be inverted, so infinitely many coefficient vectors fit the training data perfectly. Use ridge, lasso, or reduce dimensions first. Gradient descent from zero finds the solution with the smallest norm, which can generalise surprisingly well. This links to why over-parameterised neural networks do not always overfit.
:::

:::keys Key takeaways
- Omitted variables and wrong shape bias coefficients. Dependence and unequal variance spoil error bars.
- Give the sign of omitted variable bias: effect of $z$ times slope of $z$ on $x$.
- Collinearity hurts explanation, not prediction.
- Logistic coefficients multiply odds, not probabilities.
:::

## References

1. statsmodels. [Linear regression](https://www.statsmodels.org/stable/regression.html). OLS with robust and clustered covariance, as used above.
2. scikit-learn. [Linear models](https://scikit-learn.org/stable/modules/linear_model.html). Ridge, lasso and elastic net.
