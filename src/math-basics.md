eb: Get started
title: The maths you need first
lead: Every piece of maths the other pages use, explained from the start with small numbers. If a symbol ever stops you, come back here. If all of it looks familiar, skip it.
meta: No prior knowledge assumed
---
## Why this page exists

Most people do not get stuck on statistics. They get stuck on a symbol, such as $\sum$ or $\ln$, and stop reading. There are only about ten of them. Each one is a short way of writing something ordinary.

:::flow Which maths each part of the site leans on. Click a box.
n a b 20 20 140 56 | Fractions, powers | percentages | Used everywhere. Percentages against percentage points is the commonest slip.
n b b 20 100 140 56 | Sums and products | Σ and Π | Averages, variance, and multiplying probabilities.
n c b 20 180 140 56 | Logs and e | growth, decay | Likelihood, Poisson, logistic regression, entropy.
n d a 20 260 140 56 | Slopes and areas | calculus | Finding the best value, and probabilities of ranges.
n e a 20 340 140 56 | Vectors, matrices | tables of numbers | Regression with many variables, PCA, Markov chains.
n p t 300 60 170 56 | Probability | |  Needs the first three.
n q t 300 200 170 56 | Statistics | | Adds slopes and areas, for likelihood and densities.
n r t 300 320 170 56 | Regression and ML | | Adds matrices.
e a p
e b p
e c p
e c q
e d q
e d r
e e r
:::

## Percentages, points and ratios

Conversion goes from 4% to 5%. There are two correct ways to say it.

```text The same change, two descriptions
Absolute:  5% - 4%           = 1 percentage POINT
Relative:  (5 - 4) / 4       = 25 PERCENT higher
"Up 1%" is wrong. It would mean 4.04%.

Undoing a change is not symmetric:
₹100 falls 20%  -> ₹80.   To return to ₹100 it must rise 25%, because it starts from 80.
Up 50% then down 50%:  100 -> 150 -> 75
```

## Sums and products

$\sum$ (sigma) means "add these up". The small letters say where to start and stop.

$$\sum_{i=1}^{4} x_i = x_1 + x_2 + x_3 + x_4$$

```text With x = 2, 5, 1, 4
Σ x       = 2 + 5 + 1 + 4      = 12
Σ x²      = 4 + 25 + 1 + 16    = 46        square first, then add
(Σ x)²    = 12²                = 144       add first, then square: a different thing
Mean      = Σx / n = 12/4      = 3
Σ (x - 3) = -1 + 2 - 2 + 1     = 0         distances from the mean always cancel
```

$\prod$ means "multiply these together". The chance that five independent steps, each 0.9, all work is $\prod_{i=1}^5 0.9 = 0.9^5 = 0.59$.

## Powers and exponentials

| Rule | Example |
|---|---|
| $a^m \times a^n = a^{m+n}$ | $2^3 \times 2^2 = 2^5 = 32$ |
| $(a^m)^n = a^{mn}$ | $(2^3)^2 = 2^6 = 64$ |
| $a^{-n} = 1/a^n$ | $2^{-3} = 1/8$ |
| $a^0 = 1$ | anything to the power 0 is 1 |
| $a^{1/2} = \sqrt a$ | $9^{1/2} = 3$ |

**The number $e \approx 2.718$** appears whenever something grows or shrinks continuously. Put ₹1 in a bank at 100% interest a year. Paid once, you get ₹2. Paid monthly, ₹2.61. Paid every instant, ₹2.718. That limit is $e$. In probability it appears through this fact:

$$\left(1 - \frac1n\right)^n \to e^{-1} = 0.368$$

A one-in-a-hundred event, tried a hundred times, fails to appear at all about 37% of the time.

## Logarithms: the power question

$\log$ asks: **what power gives me this number?** $\log_{10} 1000 = 3$ because $10^3 = 1000$. The **natural log**, written $\ln$, uses $e$ as its base.

| Rule | Why it matters here |
|---|---|
| $\ln(ab) = \ln a + \ln b$ | Turns long products of probabilities into sums |
| $\ln(a/b) = \ln a - \ln b$ | Compares two rates |
| $\ln(a^k) = k\ln a$ | Brings the unknown down from the power |
| $\ln(e^x) = x$ | Undoes the exponential |

```text Example: solve for an unknown power
How many tries until a 5% event is 90% likely to have happened?
1 - 0.95^n = 0.90     ->   0.95^n = 0.10
Take logs:             n ln(0.95) = ln(0.10)
                       n = -2.303 / -0.0513 = 44.9,  so 45 tries
```

**Why computers use logs.** Multiply 0.01 by itself 200 times and you get $10^{-400}$, which a computer stores as zero. The sum of logs is −921, which is no trouble at all.

**Reading log changes.** For small changes, a difference in $\ln$ is a percentage: $\ln(105) - \ln(100) = 0.0488$, close to 5%.

## Functions and graphs you should recognise

| Shape | Formula | Where you meet it |
|---|---|---|
| Straight line | $y = a + bx$ | Regression. $b$ is the rise for each step right |
| Parabola | $y = x^2$ | Squared error. One lowest point |
| Exponential decay | $y = e^{-x}$ | Waiting times. Falls fast, then flattens |
| Bell | $y = e^{-x^2/2}$ | The normal distribution |
| S-curve (sigmoid) | $y = \frac{1}{1+e^{-x}}$ | Turns any number into a probability |

## Slopes: the derivative

The **derivative** is the steepness of a curve at one point: if I move a tiny step right, how much does the height change?

```text Example: the slope of x² at x = 3
Move from 3 to 3.001:   3.001² - 3² = 0.006001
Divide by the step:     0.006001 / 0.001 = 6.001
Smaller steps give exactly 6.  The rule: the slope of x² is 2x.
```

| Function | Its slope |
|---|---|
| constant | 0 |
| $x^n$ | $n x^{n-1}$ |
| $e^x$ | $e^x$ |
| $\ln x$ | $1/x$ |
| $f(g(x))$ | $f'(g(x)) \times g'(x)$, the chain rule |

**What it is for: finding the best value.** At the top of a hill, or the bottom of a valley, the slope is zero. So to minimise or maximise, set the derivative to zero.

```text Example: which single number is closest to 2, 4 and 9, in squared distance?
Error(m)  = (2-m)² + (4-m)² + (9-m)²
Slope     = -2(2-m) - 2(4-m) - 2(9-m) = -30 + 6m
Set to 0:   m = 5        and 5 is the average of 2, 4 and 9
```

That tiny proof explains why squared error leads to averages everywhere in statistics.

**Gradient.** With several inputs there is one slope for each. The list of slopes is the gradient. **Gradient descent** takes small steps against it, downhill, when there is no neat formula. This is how neural networks learn.

## Areas: the integral

The **integral** $\int_a^b f(x)\,dx$ is the area under a curve between $a$ and $b$. Think of a sum of very thin rectangles. In probability, area is chance.

```text Example: the density f(x) = 2x for x between 0 and 1
Is it a valid density?   Total area = triangle, ½ x 1 x 2 = 1.    Yes
P(x below 0.5)           smaller triangle, ½ x 0.5 x 1 = 0.25
Mean                     ∫ x · 2x dx = 2/3                        more weight on the right
```

You rarely need to integrate by hand in an interview. You do need to know that probability is an area, and that a total area must equal 1.

## Vectors and matrices

A **vector** is a list of numbers. A **matrix** is a table of numbers. Your dataset is a matrix: one row for each customer, one column for each feature.

**Dot product**: multiply matching positions and add. It is a weighted sum, and it is what every linear model does.

```text Example: a score as a dot product
Customer  = [age 30, orders 5, returns 1]
Weights   = [0.1,     2,        -3]
Score     = 30 x 0.1 + 5 x 2 + 1 x (-3) = 3 + 10 - 3 = 10
```

**Matrix times vector**: one dot product for each row. So $X\beta$ gives a prediction for every customer at once.

```text Example: two customers, two features
[ 1  2 ]   [ 10 ]     [ 1x10 + 2x5 ]     [ 20 ]
[ 3  4 ] x [  5 ]  =  [ 3x10 + 4x5 ]  =  [ 50 ]
```

- **Transpose** $X^\top$: turn rows into columns.
- **Inverse** $A^{-1}$: the matrix that undoes $A$, like 1/5 undoes 5. It does not exist if one column can be built from the others, which is the collinearity problem in regression.
- **Length of a vector**: $\sqrt{x_1^2 + x_2^2 + \dots}$, Pythagoras in many dimensions.
- **Cosine similarity**: the dot product divided by both lengths. 1 means the same direction, and 0 unrelated. Embedding search uses it, and correlation is the same thing after subtracting the means.

## Greek letters and other symbols

| Symbol | Say | Usually means |
|---|---|---|
| $\mu$ | mew | true mean |
| $\sigma$, $\sigma^2$ | sigma | true standard deviation, variance |
| $\lambda$ | lambda | a rate, or the strength of a penalty |
| $\theta$ | theta | any unknown parameter |
| $\alpha$, $\beta$ | alpha, beta | error rates in testing, coefficients in regression |
| $\rho$ | row | correlation |
| $\varepsilon$ | epsilon | random error |
| $\hat{\ }$ (hat) | hat | estimated from data |
| $\bar x$ (bar) | x bar | sample average |
| $\sim$ | is distributed as | |
| $\propto$ | proportional to | equal except for a constant |
| $\approx$ | about equal | |
| $\mid$ | given | |

## Practice

:::qa [Math basics|1] A price rises 25% and then falls 20%. What is the net change?
None. $1.25 \times 0.80 = 1.00$. Percentage changes multiply; they do not add.
:::

:::qa [Math basics|1] Solve $e^{-2t} = 0.1$ for $t$. Where would you meet this?
Take natural logs: $-2t = \ln 0.1 = -2.303$, so $t = 1.15$. It answers "how long until there is a 90% chance that an event with rate 2 has happened?".
:::

:::qa [Math basics|2] Why do we maximise the log of a likelihood and not the likelihood itself?
The log of a product is a sum, which is easier to differentiate and does not shrink to zero on a computer. As $\ln$ always rises when its input rises, the highest point stays at the same place.
:::

:::qa [Math basics|2] Which value of $p$ makes $p(1-p)$ largest, and why does it matter?
The slope is $1 - 2p$, which is zero at $p = 0.5$. So a yes/no outcome is most variable when it is 50/50. That is why pollsters use 0.25 as the worst-case variance when they plan a survey.
:::

:::keys Key takeaways
- Percent and percentage point are different things.
- Logs turn products into sums and bring powers down.
- Slope zero finds the best value. Area under a density is probability.
- A linear model is a dot product.
:::
