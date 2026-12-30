eb: Probability · 5 of 8
title: Joint, conditional and order statistics
lead: Questions with two or more random quantities at once. This page covers averaging in stages (the tower rule), splitting variance into parts, the largest and smallest of a group, and areas under constraints, which together solve most "hard" interview questions.
meta: Runnable: tower.py
---
## The question behind this page

You have 100 candidates' scores, uniform between 0 and 1. What do you expect the best score to be? What about the best of 10? And if a customer places a random number of orders, each of a random size, how uncertain is their total? Each has a short answer once you know the right tool.

## Joint distributions in one minute

A **joint distribution** gives the probability of every combination of values. From it you can get two others:

- **Marginal**: ignore the other variable by adding over it. $f_X(x) = \int f(x,y)\,dy$.
- **Conditional**: fix the other variable and rescale. $f(y \mid x) = f(x,y)/f_X(x)$.

$X$ and $Y$ are independent exactly when the joint equals the product of the marginals everywhere.

```text Example: device and purchase, as shares of all sessions
              Buys     Does not     Total
Mobile        0.03       0.57        0.60
Desktop       0.04       0.36        0.40
Total         0.07       0.93        1.00

Marginal       P(buys) = 0.07
Conditional    P(buys | mobile) = 0.03/0.60 = 5%      P(buys | desktop) = 0.04/0.40 = 10%
Independent?   0.60 x 0.07 = 0.042, not 0.03. No.
```

## The tower rule: average in stages

$$E[X] = E\big[\,E[X \mid Y]\,\big]$$

In words: find the average within each case, then average those over the cases. It is the law of total probability for expectations. Reach for it when a random quantity depends on another random quantity.

```text Example: a random number of random things
A customer places N orders a year, average 5. Each order averages ₹900, independent of N.
E[total | N] = 900 N
E[total]     = 900 x E[N] = 4,500
```

## Law of total variance: within plus between

$$\mathrm{Var}(X) = \underbrace{E[\mathrm{Var}(X \mid Y)]}_{\text{within groups}} + \underbrace{\mathrm{Var}(E[X \mid Y])}_{\text{between groups}}$$

For a random sum of $N$ independent items with mean $\mu$ and variance $\sigma^2$, this gives $E[N]\sigma^2 + \mathrm{Var}(N)\mu^2$.

```python tower.py
import numpy as np
rng = np.random.default_rng(3)
M = 400_000

N = rng.poisson(5, M)                         # orders per customer: mean 5, variance 5
mean, sd = 900, 400                           # size of each order
total = N * mean + sd * np.sqrt(N) * rng.normal(size=M)

within  = 5 * sd**2                           # E[N] * sigma^2
between = 5 * mean**2                         # Var(N) * mu^2
print("mean      formula", 5 * mean, "  simulated", round(total.mean()))
print("std dev   formula", round((within + between) ** 0.5), "  simulated", round(total.std()))
print(f"share of variance from HOW MANY orders: {between / (within + between):.0%}")
```

Most of the uncertainty in yearly spend comes from how often customers order, not from how much each order is worth. That is a useful product insight taken straight from a formula. The same split underlies ANOVA, $R^2$, and the advice that more tasks beat more repeated runs when evaluating a model.

## Order statistics: the largest and smallest

For the **maximum**, use the fact that the largest is below $x$ only if all of them are. For the **minimum**, use the opposite.

$$P(\max \le x) = F(x)^n \qquad\qquad P(\min > x) = \big(1 - F(x)\big)^n$$

For $n$ uniform values on 0 to 1, the $k$-th smallest has mean $\frac{k}{n+1}$. Think of $n$ points cutting the line into $n+1$ gaps that are equal on average.

```text Examples: expected maximum and minimum
Best of 100 uniform scores           100/101 = 0.990
Best of 10 uniform scores            10/11   = 0.909
Highest of 3 dice, on average        6 - (1³+2³+3³+4³+5³)/6³ = 6 - 225/216 = 4.96
Slowest of 5 calls, each exponential with mean 100 ms
     100 x (1 + 1/2 + 1/3 + 1/4 + 1/5) = 228 ms
Fastest of the same 5 calls          100/5 = 20 ms
```

The "slowest of 5 calls" line is **tail latency**: if a page waits for five services, its typical time is set by the worst one. With 100 parallel calls that are each slow 1% of the time, $1 - 0.99^{100} = 63\%$ of pages see at least one slow call.

:::warn The winner's curse
If you pick the best of 20 models by noisy validation score, the winner's score is inflated, because you selected for luck as well as skill. For 20 equal models with noise of 1 point, the top score is about 1.9 points too high. Always re-measure the winner on fresh data.
:::

## Geometric probability: turn it into an area

With two independent uniform variables, every pair is a point in a unit square, and probability is area.

```text Example: the meeting problem
Two people each arrive at a random time between 12:00 and 13:00, and wait 15 minutes.
Chance they meet?

Let x, y be arrival times in hours. They meet if |x - y| < 1/4.
The square has area 1. The two corner triangles where they miss have legs 3/4.
Missing area = 2 x (1/2)(3/4)² = 9/16
P(meet) = 7/16 = 43.75%
```

## Transformations

If $Y = g(X)$ and you need its distribution, work with the distribution function: write $P(Y \le y)$, solve for $X$, then differentiate. Never plug into the density directly.

```text Example: X uniform on 0 to 1, Y = -ln(X)
P(Y <= y) = P(-ln X <= y) = P(X >= e^(-y)) = 1 - e^(-y)
So Y is exponential with rate 1.
This is how a computer makes exponential random numbers from uniform ones.
```

## The bivariate normal and regression to the mean

If two standardised variables are jointly normal with correlation $\rho$, then the best guess for one given the other is

$$E[Y \mid X = x] = \rho x$$

Because $|\rho| < 1$, the prediction is always closer to average than the input. This is **regression to the mean**.

```text Example: the "coaching works" illusion
Salespeople's quarterly results have correlation 0.5 from quarter to quarter.
The bottom group averaged 1.6 standard deviations below the mean, and was coached.
Next quarter they average 0.5 x (-1.6) = -0.8.
They "halved the gap". With no coaching at all, the same thing happens.
The top group slips back too, and nobody writes a report about that.
```

Any programme that is given to the worst performers needs a control group. In an interview, "we intervened on the worst stores and they improved" is an invitation to say this.

:::say Say it in the interview: regression to the mean
"An extreme result is usually part skill and part luck. The luck does not repeat, so the next result tends to be nearer the average, even if nothing changed. If we pick the ten worst stores, act, and see improvement, I cannot credit the action until I compare with similar stores that we left alone."
:::

## Worked by hand

### A joint table, end to end

Two servers, A and B. $X$ is the number of failures of A today, and $Y$ of B.

| | $Y=0$ | $Y=1$ | Total for $X$ |
|---|---|---|---|
| $X=0$ | 0.60 | 0.10 | 0.70 |
| $X=1$ | 0.10 | 0.20 | 0.30 |
| **Total for $Y$** | 0.70 | 0.30 | 1.00 |

```text Every question you can be asked about it
P(both fail)           the cell                         0.20
P(at least one)        1 - 0.60                         0.40
P(B fails | A fails)   0.20 / 0.30                      66.7%     against 30% overall
Independent?           0.30 x 0.30 = 0.09, not 0.20     no
E[X], E[Y]             0.30, 0.30
E[XY]                  only the (1,1) cell counts: 1 x 1 x 0.20 = 0.20
Covariance             0.20 - 0.30 x 0.30               0.11
Correlation            0.11 / (0.30 x 0.70)             0.52      each variance is 0.3 x 0.7
```

The practical reading: these are not two independent backups. When one fails, the other probably has too.

### A continuous example, without fear

**$X$ and $Y$ are two random points on 0 to 1. What is the chance that $Y$ is more than twice $X$?**

:::walk
1. **Draw the square.** $X$ goes across and $Y$ goes up. Its area is 1, so area *is* probability.
2. **Draw the line** $y = 2x$. It starts at the corner (0, 0) and reaches the top at $x = 0.5$.
3. **Find the right side.** "$Y$ more than $2X$" is above the line: a triangle with corners (0, 0), (0, 1) and (0.5, 1).
4. **Area** = ½ × 0.5 × 1 = 0.25. So the answer is 25%.
:::

If the density were not flat, you would integrate over that same triangle. The drawing is the same, and only the last step changes.

### The tower rule on real money

**Weekend days are 2 in 7. Average sales are ₹90,000 on weekends and ₹50,000 on weekdays. What is the average day?**

```text Average of averages, weighted by how often each occurs
(2/7) x 90,000 + (5/7) x 50,000 = 25,714 + 35,714 = ₹61,429
Wrong: (90,000 + 50,000) / 2 = ₹70,000. It treats weekends as half of all days.
```

### Splitting the variance

Same shop: the standard deviation is ₹10,000 *within* each type of day. How variable is a random day?

```text Within plus between
Within    10,000²                                             = 100,000,000
Between   (2/7)(90,000 - 61,429)² + (5/7)(50,000 - 61,429)²   = 326,530,612
Total     426,530,612      standard deviation                 = ₹20,653
77% of the variation is simply weekend against weekday.
```

If you forecast without knowing the day of the week, you are off by about ₹20,650. If you know it, by about ₹10,000. That is the value of one good feature.

## Going deeper

### Deriving the law of total variance

:::walk
1. Start with $\mathrm{Var}(X) = E[X^2] - E[X]^2$ and apply the tower rule to each part.
2. $E[X^2] = E\big[E[X^2 \mid Y]\big] = E\big[\mathrm{Var}(X \mid Y) + E[X \mid Y]^2\big]$.
3. So $\mathrm{Var}(X) = E[\mathrm{Var}(X \mid Y)] + E\big[E[X \mid Y]^2\big] - E\big[E[X \mid Y]\big]^2$.
4. The last two terms are the variance of $E[X \mid Y]$. Done.
:::

### The density of an order statistic, without memorising it

For the $k$-th smallest of $n$ to be near $x$, you need $k-1$ values below, one at $x$, and $n-k$ above. Count the arrangements:

$$f_{(k)}(x) = \frac{n!}{(k-1)!\,(n-k)!}\,F(x)^{k-1} f(x)\,\big(1-F(x)\big)^{n-k}$$

For uniforms this is Beta$(k, n-k+1)$, whose mean is $k/(n+1)$, the fact used above. Its variance tells you how noisy a sample percentile is.

```text Example: how noisy is a p95 from 200 requests?
The 190th smallest of 200, as a fraction of the distribution, is Beta(190, 11).
Mean 0.945, standard deviation 0.016.
So your "p95" is really somewhere between about the 91st and 97th percentile.
In the tail, where values are spread out, that can be a large range in milliseconds.
```

### Conditional distribution of a bivariate normal

$$Y \mid X = x \;\sim\; N\!\left(\mu_Y + \rho\frac{\sigma_Y}{\sigma_X}(x - \mu_X),\;\; \sigma_Y^2(1-\rho^2)\right)$$

Two readings. The mean is the regression line. And knowing $X$ removes a share $\rho^2$ of the variance of $Y$, *whatever* value $X$ took. That is where $R^2 = \rho^2$ and the CUPED factor $1 - \rho^2$ come from.

```text Example: predict a final exam from a midterm
Midterm: mean 60, sd 10.   Final: mean 65, sd 12.   Correlation 0.6.   A student scored 80.
Predicted final = 65 + 0.6 x (12/10) x (80 - 60) = 79.4
Spread          = 12 x sqrt(1 - 0.36) = 9.6
P(final above 90) = P(Z > (90 - 79.4)/9.6) = P(Z > 1.10) = 13.5%
```

### Transformations in two dimensions

When you change variables, areas stretch, and the density must be multiplied by the absolute determinant of the **Jacobian**, the matrix of partial derivatives of the old variables in terms of the new. The classic use is polar coordinates, $dx\,dy = r\,dr\,d\theta$. It proves that $\int e^{-x^2/2}dx = \sqrt{2\pi}$, and gives the Box-Muller recipe for normals: $R = \sqrt{-2\ln U_1}$, $\Theta = 2\pi U_2$.

### Correlation does not describe joint extremes

Two variables can have the same correlation and very different behaviour when things go wrong. A **copula** separates each variable's own shape from how they move together.

```python tail_dependence.py
import numpy as np
rng = np.random.default_rng(73); n, rho = 2_000_000, 0.5
L = np.array([[1, 0], [rho, np.sqrt(1 - rho**2)]])
z = rng.normal(size=(n, 2)) @ L.T
t = (rng.normal(size=(n, 2)) @ L.T) / np.sqrt(rng.chisquare(3, n) / 3)[:, None]     # one shared shock per row
for name, x in (("normal", z), ("t, 3 degrees of freedom", t)):
    q = np.quantile(x, 0.99, axis=0); both = np.mean((x > q).all(axis=1))
    rank = np.corrcoef(x.argsort(0).argsort(0).T)[0, 1]
    print(f"{name:25} rank correlation {rank:.2f}   P(second in its worst 1% | first is) = {both / 0.01:.0%}")
```

Similar rank correlation, but the shared shock makes joint disasters about two and a half times as likely. Risk models that assumed normal dependence have failed for this reason.

## Traps

- **Forgetting the region.** For a joint density on a triangle, the limits of one integral depend on the other variable. Draw it.
- **Thinking product-shaped densities on a triangle are independent.** If the possible range of $Y$ depends on $X$, they are dependent.
- **Conditioning on a zero-probability event casually.** "Given $X = 0.5$" needs the density form, not the ratio of probabilities.
- **Using the mean of a maximum as if it were the maximum of the means.** $E[\max(X, Y)] \ge \max(E[X], E[Y])$.

## Practice

:::qa [Joint|1] Two independent uniform values on 0 to 1. What is the chance their sum is more than 1.5?
Area of the corner triangle with legs 0.5: $\frac12 \times 0.5^2 = 1/8$.
:::

:::qa [Joint|2] You draw uniform values on 0 to 1 until the running total exceeds 1. How many draws do you expect?
$e \approx 2.718$. The chance that $n$ uniforms still sum to at most 1 is the volume of a simplex, $1/n!$. The expected count is $\sum_{n\ge0} P(\text{more than } n \text{ draws}) = \sum_{n \ge 0} 1/n! = e$. The identity $E[N] = \sum_{n\ge0} P(N > n)$ is worth remembering.
:::

:::qa [Joint|2] A stick is broken at two uniform random points. What is the chance the pieces form a triangle?
1/4. A triangle needs every piece shorter than half. The three pieces are symmetric, and the chance that a particular piece is at least half is 1/4 (both cuts fall in one half for an end piece). At most one piece can be that long, so the chance of failure is $3 \times 1/4$.
:::

:::qa [Joint|2] X and Y are independent standard normals. What is $P(X > 0 \text{ and } X + Y > 0)$?
3/8. The pair is symmetric around the origin, so only angles matter. $X > 0$ is a half-plane and $X + Y > 0$ is another, rotated by 45°. They overlap in an angle of 180° − 45° = 135°, and $135/360 = 3/8$.
:::

:::qa [Joint|3] What is the expected maximum of two independent standard normals?
$1/\sqrt{\pi} \approx 0.564$. Use $\max(X,Y) = \frac{X+Y}{2} + \frac{|X-Y|}{2}$. The first part averages 0. $X - Y$ is normal with variance 2, and $E|N(0,\sigma^2)| = \sigma\sqrt{2/\pi}$, so the second part is $\frac12 \sqrt2 \sqrt{2/\pi} = 1/\sqrt\pi$.
:::

:::qa [Joint|3] You have 10 servers with independent exponential lifetimes, mean 1 year each. How long until all have failed? How long until the first 3 have?
Because of memorylessness, with $k$ servers alive the next failure takes $1/k$ years on average. All: $1 + \frac12 + \dots + \frac1{10} = 2.93$ years. First three: $\frac1{10} + \frac19 + \frac18 = 0.336$ years.
:::

:::keys Key takeaways
- Average in stages with the tower rule. Split variance into within and between.
- Maximum: $F(x)^n$. Minimum: $1-(1-F)^n$. Uniform order statistics have means $k/(n+1)$.
- Two uniforms: draw the square and find the area.
- Extremes regress to the mean, so selected groups need controls.
:::

## References

1. Blitzstein and Hwang. [Introduction to Probability](http://probabilitybook.net). Chapter 7 (joint distributions), Chapter 8 (transformations and order statistics) and Chapter 9 (conditional expectation).
