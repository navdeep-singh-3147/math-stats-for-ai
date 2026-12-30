eb: Probability · 3 of 8
title: Random variables and expectation
lead: Expected value answers half of all quant questions and most capacity-planning ones. The single most useful fact is that expectations add even when things are dependent. This page covers it, then variance, covariance, and the tricks built on them.
meta: Runnable: indicators.py
---
## The question behind this page

You shard 1,000 customers at random across 1,000 partitions. How many partitions sit empty? Working out the probability of every possible pattern is hopeless. With one idea, the answer takes two lines: about 368.

## Random variables and expected value

A **random variable** is a number whose value depends on chance: tomorrow's orders, the sum of two dice. Its **expected value** is the average you would get over a very large number of repeats:

$$E[X] = \sum_x x\,P(X = x) \qquad\text{or}\qquad E[X] = \int x f(x)\,dx$$

For a function of $X$ you do not need a new distribution. Weight the function by the same probabilities: $E[g(X)] = \sum g(x)P(X=x)$.

```text Example: should we offer free returns?
Order margin           ₹300
Return rate            20%, and each return costs us ₹450

Outcome      Margin           Probability     Product
Kept          300                0.80           240
Returned      300 - 300 - 450    0.20           -90
                                                ----
Expected profit per order                       ₹150
```

:::warn Expected value is not the value you expect
The expected roll of a die is 3.5, which never occurs. And $E[g(X)] \ne g(E[X])$ in general. If a trip takes 1 hour half the time and 3 hours otherwise, the average speed over 60 km is $E[60/T] = 40$ km/h, not $60/E[T] = 30$ km/h. For a function that curves upward, $E[g(X)] \ge g(E[X])$. This is **Jensen's inequality**.
:::

## Linearity: the idea to reach for first

$$E[X + Y] = E[X] + E[Y] \quad\text{always, even if } X \text{ and } Y \text{ are dependent}$$

An **indicator variable** is 1 if an event happens and 0 otherwise. Its expected value is the probability of the event. Together these give a recipe that solves any "expected number of" question where you can list the things being counted.

:::walk
1. **Break the count into yes/no pieces**, one indicator per item, pair or position.
2. **Find the probability of one piece.** Symmetry usually makes them all equal.
3. **Add.** Do not worry about dependence. Linearity does not need independence.
:::

```text Example: empty partitions
Let I_j = 1 if partition j is empty, for j = 1..1000.
P(partition j empty) = (999/1000)^1000 = 0.3677
E[empty] = 1000 x 0.3677 = 367.7

The I_j are dependent (they cannot all be 1), and it does not matter.
```

```python indicators.py
import numpy as np
rng = np.random.default_rng(0)

# 1. empty partitions: 1000 customers into 1000 shards
sims = [1000 - len(np.unique(rng.integers(0, 1000, 1000))) for _ in range(4000)]
print("empty shards      formula", round(1000 * 0.999**1000, 1), " simulated", round(np.mean(sims), 1))

# 2. people who get their own hat back (100 people)
sims = [np.sum(rng.permutation(100) == np.arange(100)) for _ in range(20000)]
print("own hat           formula 1.0   simulated", round(np.mean(sims), 2))

# 3. runs in 20 fair flips: 1 + one for each place where the coin changes
flips = rng.integers(0, 2, (50000, 20))
print("runs in 20 flips  formula", 1 + 19 * 0.5, " simulated", round(1 + np.mean(np.sum(flips[:, 1:] != flips[:, :-1], axis=1)), 2))

# 4. distinct types seen after 100 draws from 50 equally likely types
sims = [len(np.unique(rng.integers(0, 50, 100))) for _ in range(20000)]
print("types seen        formula", round(50 * (1 - 0.98**100), 2), " simulated", round(np.mean(sims), 2))
```

The hat answer is worth remembering: on average exactly one person gets their own hat, whether there are 3 people or 3 million, because $n \times \frac1n = 1$.

## First-step analysis: expected time until something

When the question is "how long until", linearity over items does not fit. Instead, write an equation for the expected remaining time from each **state**, by looking one step ahead.

:::flow Flips until two heads in a row. Each state needs only what matters for the future.
n s b 60 40 170 60 | State 0 | no progress | Start here, and return here after any tail. Call the expected remaining flips E0.
n h a 330 40 170 60 | State H | last flip was heads | One head in hand. Call the expected remaining flips E1.
n d t 600 40 140 60 | Done | HH seen | Zero flips remain.
e s h heads ½
e h d heads ½
:::

From state 0 a tail (½) leaves you in state 0. From state H a tail (½) sends you back to state 0.

```text Example: expected flips until HH
E0 = 1 + ½ E1 + ½ E0        flip once; heads moves to H, tails stays
E1 = 1 + ½ (0) + ½ E0       flip once; heads finishes, tails goes back

From the first:  E0 = 2 + E1
Substitute:      E1 = 1 + ½ (2 + E1)  ->  E1 = 4
So               E0 = 6

And for HT:  from H, a head KEEPS you in H instead of sending you back.
E1 = 1 + ½ E1  ->  E1 = 2,  E0 = 2 + E1 = 4
```

HH takes 6 flips on average and HT takes 4, although each has probability 1/4 in any two given flips. A failed attempt at HH loses all progress, and a failed attempt at HT keeps its H. This is a favourite follow-up.

### Coupon collector

You collect one of $n$ equally likely types at each step. How long until you have them all? Once you hold $k$ types, a new one appears with probability $(n-k)/n$, so it takes $n/(n-k)$ steps on average. Adding up the stages:

$$E = n\left(1 + \tfrac12 + \tfrac13 + \dots + \tfrac1n\right) \approx n \ln n + 0.577\,n$$

For a die it is $6(1 + \frac12 + \dots + \frac16) = 14.7$ rolls. The last coupon alone takes $n$ steps on average, which is why the end of any coverage effort is slow, such as testing every code path with random inputs.

## Variance: how far from average

$$\mathrm{Var}(X) = E\big[(X - \mu)^2\big] = E[X^2] - (E[X])^2$$

The **standard deviation** is the square root of the variance, back in the original units. The rules that matter:

| Rule | Note |
|---|---|
| $\mathrm{Var}(aX + b) = a^2\,\mathrm{Var}(X)$ | Shifting does nothing. Scaling is squared. |
| $\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\,\mathrm{Cov}(X,Y)$ | Always true |
| $\mathrm{Var}(X - Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) - 2\,\mathrm{Cov}(X,Y)$ | Independent: variances still **add** |
| $\mathrm{Var}(\bar X) = \sigma^2/n$ | For independent values. The reason averages are stable. |

```text Example: one big bet or a hundred small ones
Bet ₹100 once on a fair coin (win or lose ₹100)
   variance = 100² = 10,000                      standard deviation ₹100
Bet ₹1 a hundred times, independently
   variance = 100 x 1² = 100                     standard deviation ₹10
Same expected value (zero), same total staked, a tenth of the swing.
```

The same arithmetic is why insurers pool policies, why portfolios are diversified, and why averaging several model runs steadies a metric. It also shows the limit: if the bets are all on the *same* coin, the covariance terms bring back the full ₹100.

## Covariance and correlation

$$\mathrm{Cov}(X,Y) = E[XY] - E[X]E[Y] \qquad \rho = \frac{\mathrm{Cov}(X,Y)}{\sigma_X \sigma_Y} \in [-1, 1]$$

Covariance is positive when two things tend to be high together. Its size depends on units, so we divide by the standard deviations to get **correlation**, which has none.

- **Independent implies zero correlation.** The reverse is false. If $X$ is −1, 0 or 1 with equal chance and $Y = X^2$, the correlation is 0 yet $Y$ is completely determined by $X$. Correlation only measures *straight-line* association.
- **The exception:** if $X$ and $Y$ are *jointly* normal, zero correlation does imply independence.

### Averages of correlated values

If $n$ values each have variance $\sigma^2$ and every pair has correlation $\rho$, then

$$\mathrm{Var}(\bar X) = \frac{\sigma^2}{n}\big(1 + (n-1)\rho\big) \;\longrightarrow\; \rho\,\sigma^2 \text{ as } n \to \infty$$

More data stops helping. With $\rho = 0.1$, a million values are no better than about 10 independent ones. The same formula explains why random forests choose random features for each split (to lower $\rho$ between trees), and why 200 eval runs on 40 tasks are worth far fewer than 200.

:::say Say it in the interview: "what is the difference between covariance and correlation?"
"Both measure whether two quantities move together. Covariance carries the units of both, so its size is hard to read: change metres to centimetres and it grows a hundred times. Correlation divides by the two standard deviations, so it is always between −1 and 1 and comparable across pairs. Both only see linear relationships, so I would always look at a scatter plot, and zero correlation does not mean independent."
:::

## Worked by hand

### From a table to a mean and a standard deviation

A shop records how many items people buy. Here is the **distribution**: every value and its probability. A table like this is called a **probability mass function** (PMF).

| Items $x$ | Probability | $x \times P$ | $x^2 \times P$ |
|---|---|---|---|
| 0 | 0.50 | 0 | 0 |
| 1 | 0.30 | 0.30 | 0.30 |
| 2 | 0.15 | 0.30 | 0.60 |
| 5 | 0.05 | 0.25 | 1.25 |
| **Sum** | **1.00** | **0.85** | **2.15** |

:::walk
1. **Mean** = sum of the third column = 0.85 items.
2. **Mean of the squares** = sum of the fourth column = 2.15.
3. **Variance** = 2.15 − 0.85² = 2.15 − 0.7225 = 1.4275.
4. **Standard deviation** = √1.4275 = 1.19 items.
:::

The standard deviation is larger than the mean. That tells you most people buy little and a few buy a lot.

### PMF, PDF and CDF in plain words

- **PMF**: for things you count. It gives the probability of each exact value.
- **PDF** (density): for things you measure, such as time. The chance of *exactly* 3.000... minutes is zero, so you ask for a range, and probability is the area under the curve.
- **CDF**: works for both. $F(x)$ is the chance of being at or below $x$. It climbs from 0 to 1.

```text Example: using a CDF, with the shop's table
F(0) = 0.50     F(1) = 0.80     F(2) = 0.95     F(5) = 1.00
P(more than 1 item)   = 1 - F(1)     = 0.20
P(1 or 2 items)       = F(2) - F(0)  = 0.45
Median                = first value where F reaches 0.5 = 0 items
```

### Covariance and correlation from five rows

Do the two move together? Compare each value with its own average, and multiply the pairs.

| Ads (₹000) | Orders | Ads − 3 | Orders − 20 | Product |
|---|---|---|---|---|
| 1 | 14 | −2 | −6 | 12 |
| 2 | 17 | −1 | −3 | 3 |
| 3 | 19 | 0 | −1 | 0 |
| 4 | 24 | 1 | 4 | 4 |
| 5 | 26 | 2 | 6 | 12 |

```text Finishing the calculation
Products sum to 31.  Squares of (Ads - 3): 10.  Squares of (Orders - 20): 36+9+1+16+36 = 98.
Covariance   = 31 / 4              = 7.75        (divide by n - 1)
Correlation  = 31 / sqrt(10 x 98)  = 0.990
```

When both are above average together, or both below, the product is positive and pushes the sum up. When one is high while the other is low, it is negative.

### Adding a constant or scaling

```text Example: every price rises by ₹10, or by 10%
Prices: mean 200, standard deviation 50
Add ₹10 to all       mean 210     sd 50     everyone shifts, nobody moves apart
Multiply by 1.1      mean 220     sd 55     the gaps stretch too
```

## Going deeper

### Proof that expectations add, dependence or not

$$E[X+Y] = \sum_{x,y}(x+y)P(x,y) = \sum_x x \underbrace{\sum_y P(x,y)}_{P(x)} + \sum_y y\underbrace{\sum_x P(x,y)}_{P(y)} = E[X] + E[Y]$$

Nowhere did we split $P(x,y)$ into a product, so independence was never used. For $E[XY]$ you would need exactly that split.

### Variance with indicators

For a count $N = \sum I_i$, use pairs: $E[N^2] = E[N] + \sum_{i \ne j}P(I_i = 1, I_j = 1)$.

```text Example: variance of the number of people who get their own hat
E[N] = n x 1/n = 1
P(two given people both match) = 1/(n(n-1)),  and there are n(n-1) ordered pairs
E[N²] = 1 + 1 = 2
Var(N) = 2 - 1² = 1
Mean 1 and variance 1, for any n of 2 or more. N is close to Poisson(1), so P(N = 0) is near e^(-1).
```

This is the **Poisson approximation**: a count of many rare, weakly dependent events is close to Poisson with the same mean. It gives quick answers to "what is the chance of none?".

### Expected time for any pattern

First-step equations always work, but there is a shortcut for fair coins. For each length $k$, check whether the first $k$ symbols of the pattern equal its last $k$. Add $2^k$ for each match, including the full length.

| Pattern | Matching lengths | Expected flips |
|---|---|---|
| HHH | 1, 2, 3 | 2 + 4 + 8 = 14 |
| HTH | 1, 3 | 2 + 8 = 10 |
| HHT, HTT | 3 | 8 |
| HTHT | 2, 4 | 4 + 16 = 20 |

A pattern that overlaps itself comes in clusters. Its long-run frequency is the same as any other of its length, so the gaps *between* clusters must be longer, and so is the wait for the first.

### Which pattern comes first is not transitive

Between two three-flip patterns, the second player can always choose a better one (Penney's game). Against HHH choose THH: the only way HHH wins is in the first three flips, so THH wins 7/8 of the time. A longer average wait does not tell you who comes first.

### Conditional expectation is the best prediction

Among all functions $g(X)$, the one that minimises $E[(Y - g(X))^2]$ is $g(X) = E[Y \mid X]$. This is why models trained with squared error estimate the conditional **mean**, and models trained with absolute error the conditional **median**. If your delivery-time model must not be late, neither is right: train for a high quantile using the pinball loss.

```text Example: the loss chooses the answer
Delivery times for one route: 20, 22, 25, 30, 78 minutes
Squared error  -> predicts 35     the mean, later than 4 of the 5
Absolute error -> predicts 25     the median, exceeded 2 times in 5
90% quantile   -> predicts near 78, a promise you can keep
```

## Traps

- **Multiplying expectations of dependent variables.** $E[XY] = E[X]E[Y]$ needs zero covariance.
- **Subtracting variances for a difference.** For independent variables the variance of $X - Y$ is the *sum*. This is why comparing two noisy groups needs so much data.
- **Averaging ratios.** The average of per-user click rates is not total clicks over total views. Decide which one you want.
- **Infinite expectations.** In the St Petersburg game you win ₹2^k if the first head comes on flip $k$. The expected value is infinite, yet nobody would pay ₹10,000 to play. Mention limited bankrolls and that people value money on a curve, such as its logarithm.

## Practice

:::qa [Expectation|1] What is the expected number of rolls of a die until you see a six?
6. If $E$ is the answer, $E = 1 + \frac56 E$, so $E = 6$. In general, waiting for an event of probability $p$ takes $1/p$ tries on average.
:::

:::qa [Expectation|1] You roll a die and may re-roll once, keeping the second value. What is the best strategy and its value?
Re-roll if the first roll is below the value of a fresh roll, 3.5. So keep 4, 5 and 6 (average 5) and re-roll 1, 2 and 3. Value: $\frac12 \times 5 + \frac12 \times 3.5 = 4.25$. With a third roll available, compare to 4.25: keep only 5 and 6, for $\frac13 \times 5.5 + \frac23 \times 4.25 = 4.67$. Work backwards from the last decision.
:::

:::qa [Expectation|2] What is the expected number of distinct values when you roll 6 dice?
Use one indicator per face. $P(\text{face appears}) = 1 - (5/6)^6 = 0.665$. Expected distinct faces $= 6 \times 0.665 = 3.99$.
:::

:::qa [Expectation|2] In a random permutation of 1 to $n$, how many values are larger than everything before them?
Position $i$ is a record if it holds the largest of the first $i$ values, which by symmetry has probability $1/i$. The expected count is $1 + \frac12 + \dots + \frac1n \approx \ln n + 0.577$. For $n = 1000$ that is about 7.5. The same sum gives the expected number of times you update a running maximum in code.
:::

:::qa [Expectation|2] $X$ and $Y$ are independent with variances 4 and 9. What is $\mathrm{Var}(2X - 3Y + 5)$?
$4 \times 4 + 9 \times 9 = 97$. Coefficients are squared, the constant vanishes, and the minus sign becomes a plus.
:::

:::qa [Expectation|3] A stick is broken at two random points. What is the expected length of the shortest piece?
1/9 of the stick. For $n$ uniform pieces, the shortest has mean $1/n^2$. For three pieces the ordered expected lengths are $\frac19, \frac{5}{18}, \frac{11}{18}$, which sum to 1 as a check.
:::

:::qa [Expectation|3] The correlation between X and Y is 0.8, and between Y and Z is 0.8. What is the smallest possible correlation between X and Z?
Correlations are cosines of angles between vectors. $\cos^{-1}(0.8) \approx 36.9°$, so the angle between X and Z is at most $73.7°$, and $\cos(73.7°) = 2(0.8)^2 - 1 = 0.28$. In general the bound is $\rho_{xy}\rho_{yz} - \sqrt{(1-\rho_{xy}^2)(1-\rho_{yz}^2)}$, which comes from the correlation matrix having a non-negative determinant.
:::

:::keys Key takeaways
- "Expected number of": indicators plus linearity, dependence allowed.
- "Expected time until": define states, write one equation per state.
- Variances add for sums *and* differences of independent variables.
- Correlated data has an effective sample size much smaller than $n$.
:::

## References

1. Blitzstein and Hwang. [Introduction to Probability](http://probabilitybook.net). Chapter 4 covers linearity and indicators; Chapter 7 covers covariance and correlation.
