eb: Trading firms · 8 of 12
title: Brownian motion and stochastic calculus
lead: The mathematics of a path that never stops wiggling. You need a handful of facts about Brownian motion, one new rule of calculus, and the habit of using martingales instead of long calculations.
meta: Runnable: reflect.py, ito.py
---
## The question behind this page

"A stock moves like Brownian motion. What is the chance that its highest point this year is more than one standard deviation above the start?" You might integrate for an hour. Or you see a mirror, and answer in one line: twice the chance that it *ends* above that level, 32%.

This page builds on [Random processes](#processes). For Jane Street-style trading rounds you can skip it: candidates report that specific results about stochastic processes matter little there [[1]]. Researchers and option desks should know it.

## Brownian motion: four facts

Take a random walk with many tiny steps. In the limit you get **Brownian motion**, $W_t$.

1. It starts at 0.
2. The change over a time $t$ is normal, with mean 0 and **variance $t$**.
3. Changes over separate periods are independent.
4. The path has no jumps, but is so rough that it has no slope anywhere.

```text What "variance t" means
After 1 day:     sd 1
After 4 days:    sd 2       twice as far, not four times
After 100 days:  sd 10
Distance grows with the square root of time.
```

### The covariance trick

For $s < t$, write $W_t = W_s + (W_t - W_s)$. The second part is independent of the first. So

$$\mathrm{Cov}(W_s, W_t) = \min(s, t)$$

Most quick questions follow from this line.

```text Three questions, one trick
Correlation of W1 and W4         1 / sqrt(1 x 4)                                     = 0.5
Variance of W1 + W4              1 + 4 + 2 x 1                                       = 7
Best guess for W1, given W4 = 6  covariance / variance x 6 = 1/4 x 6                 = 1.5
P(W1 > 0 and W2 > 0)             1/4 + arcsin(corr)/(2 pi), corr = 0.707             = 3/8
```

## Martingales: do not calculate, compare

A **martingale** is a fair game: your best forecast of its future value is its value now. For a fair game that you stop at a sensible time, the average at the end is the value at the start. This is called **optional stopping**.

Three martingales solve most questions: $W_t$, then $W_t^2 - t$, and $e^{aW_t - a^2t/2}$.

:::walk
1. **Where does it end?** Start at 0, and stop at $+a$ or $-b$. From $W_t$: $p\,a - (1-p)\,b = 0$, so $p = \frac{b}{a+b}$.
2. **How long does it take?** From $W_t^2 - t$: $E[T] = E[W_T^2] = p\,a^2 + (1-p)\,b^2 = ab$.
3. **What if there is a drift?** Use the third one. It turns a biased walk into a fair game.
:::

```text Example: a price wiggles with sd 1 a day. You sell at +3 or stop at -2.
Chance to sell at +3     2 / (3 + 2)         = 40%
Average waiting time     3 x 2               = 6 days
Average profit           0.4 x 3 - 0.6 x 2   = 0       a fair game stays fair
```

No rule of entering and leaving can turn a fair game into a profitable one. Many trading ideas die at this sentence.

## The mirror: highest point of a path

What is the chance that $W$ reaches the level $a$ at any time before $t$?

Look at a path when it first touches $a$. From there, up and down are equally likely. So for every path that touches $a$ and ends *below* it, there is a mirrored one that ends *above* it. Therefore:

$$P\left(\max_{s \le t} W_s \ge a\right) = 2\,P(W_t \ge a)$$

```python reflect.py
import numpy as np
from scipy.stats import norm
rng = np.random.default_rng(211)
print("chance that the highest point is above 1 standard deviation; the mirror says", round(2 * norm.sf(1), 3))
for steps in (20, 200, 2000):
    top = np.concatenate([np.cumsum(rng.normal(0, steps**-.5, (4000, steps)), 1).max(1) for _ in range(10)])
    print(f"  checked {steps:5} times along the path: {np.mean(top >= 1):.3f}")
```

If you look only a few times, you miss some peaks. That is a useful remark in itself: a stop-loss that is checked once a day behaves differently from one that is checked all the time.

**Two more consequences.** It reaches *every* level sooner or later: as $t$ grows, the right side goes to 1. But the *average* time to reach a single level is infinite. "It will happen for certain, and you may have to wait forever" describes a bad trade very well.

## Itô's lemma: the one new rule

In ordinary calculus, a tiny change squared is so small that we ignore it. For Brownian motion we cannot. A step has size $\sqrt{dt}$, so its square is $dt$, which is not negligible: $(dW)^2 = dt$.

$$df = f'(W)\,dW + \tfrac12 f''(W)\,dt$$

The second part is new. It is there because the path wiggles, and a curved function gains from wiggling.

```text Why curvature earns money: f(x) = x²
At x = 10.  Up one:  11² - 10² = +21       Down one:  9² - 10² = -19       average +1
The slope part cancels (+20 and -20). The curvature part stays: 1/2 x 2 x 1² = 1.
This is gamma, from the options page.
```

### Using it

**What is $\int_0^t W\,dW$?** Ordinary calculus says $W^2/2$. Take $f = W^2$: $d(W^2) = 2W\,dW + dt$. So the answer is $\frac{W_t^2 - t}{2}$. The average must be 0, since it is a sum of fair bets, and $E[W_t^2] = t$ confirms it.

**Stock prices.** The usual model says that *percentage* changes are normal: $dS = \mu S\,dt + \sigma S\,dW$. With $f = \ln S$, Itô gives

$$S_t = S_0\,e^{(\mu - \sigma^2/2)t + \sigma W_t}$$

```text Where the "minus half sigma squared" comes from
A stock goes up 20% or down 20%, equally likely, each year.
Average after one year:     1.00            (1.2 + 0.8)/2
Typical after two years:    1.2 x 0.8 = 0.96, a loss of 4%, which is 2% a year
Formula:                    sigma²/2 = 0.2²/2 = 2% a year
The average stays level because a few paths do extremely well. The typical path falls.
```

```python ito.py
import numpy as np
rng = np.random.default_rng(223); n, steps = 20_000, 500; dt = 1 / steps
dW = rng.normal(0, dt**.5, (n, steps)); W = np.cumsum(dW, 1); before = np.c_[np.zeros(n), W[:, :-1]]
I = (before * dW).sum(1)                                  # the bet is placed BEFORE the step is known
print("sum of W dW against (W^2 - t)/2, largest gap of 3 paths:", np.abs(I - (W[:, -1]**2 - 1) / 2)[:3].max().round(3))
print("average", I.mean().round(3), "  variance", I.var().round(3), " (theory: 0 and 1/2)")
print("same sum, but looking ahead by one step: average", (W * dW).sum(1).mean().round(3))
S = np.exp((0.0 - 0.4**2 / 2) + 0.4 * W[:, -1])
print("stock without drift, volatility 40%: average", S.mean().round(3), "  median", np.median(S).round(3))
```

The third line is a warning for researchers. Looking just one step ahead turned a fair game into an average profit of 1. In a backtest, that is a one-row mistake.

## Mean reversion

Some quantities are pulled back to a level, such as the gap between two related prices. The standard model is **Ornstein-Uhlenbeck**: $dX = -k(X - m)\,dt + \sigma\,dW$. The further away, the stronger the pull. Measured once a day, it is an AR(1) series (see [Time series](#time-series)).

| Question | Answer | With $k = 0.1$ a day, $\sigma = 1$ |
|---|---|---|
| How far does it wander? | sd $= \sigma/\sqrt{2k}$ | 2.24 |
| How long until half the gap closes? | $\ln 2/k$ | 6.9 days |
| From 5 above the level, where in 10 days? | $5e^{-10k}$ | 1.84 above, on average |

## Integrals you should recognise

You rarely need to integrate in an interview. Match the shape and read off the answer.

```text The bell integral
integral of exp(-x²/2) over all x           = sqrt(2 pi) = 2.507
integral of exp(-a x²) over all x           = sqrt(pi / a)
E[ e^(aZ) ] for a standard normal Z         = e^(a²/2)          complete the square
E[ |Z| ]                                    = sqrt(2/pi) = 0.798
E[ Z⁴ ]                                     = 3
E[ max(Z, 0) ]                              = 1/sqrt(2 pi) = 0.399
```

The proof of the first one is a classic: square it, change to circles, and the integral becomes easy. See [Joint distributions](#joint).

:::say Say it in the interview: "why is there an extra term in Itô's lemma?"
"Over a short time dt, Brownian motion moves by about the square root of dt. So its square is about dt, the same size as the terms we keep. In ordinary calculus the square would be dt squared, and we'd drop it. With a curved function, moves up and down don't cancel: the average gain is half the curvature times the variance. That is the extra term. It's the reason why the median stock return is lower than the average one, and it's what a trader who owns options calls gamma."
:::

## Traps

- **$E[e^X] \ne e^{E[X]}$.** For a normal $X$, add half of the variance to the exponent.
- **Optional stopping without conditions.** "Play until I am 1 ahead" has no limit on losses or time, so the theorem does not apply.
- **Using ordinary calculus for $\ln S$.** You lose the $-\sigma^2/2$.
- **Reciting without a use.** Say what each result means for a price or a bet.

## Practice

:::qa [Stochastic calculus|1] What is the distribution of $W_5 - W_2$? Of $W_2 + W_5$?
The first is normal with mean 0 and variance 3. The second is $2W_2 + (W_5 - W_2)$: variance $4 \times 2 + 3 = 11$.
:::

:::qa [Stochastic calculus|2] Is $W_t^3$ a martingale? If not, what do you subtract?
Itô: $d(W^3) = 3W^2dW + 3W\,dt$. The $dt$ part is not zero, so no. $W_t^3 - 3tW_t$ is one: $d(tW) = W\,dt + t\,dW$, so three times that removes the $3W\,dt$.
:::

:::qa [Stochastic calculus|2] A stock has $\mu = 5\%$ and $\sigma = 40\%$ a year. What does the typical (median) path do?
The exponent grows at $0.05 - 0.08 = -3\%$ a year. So the median falls about 3% a year, while the average rises 5%.
:::

:::qa [Stochastic calculus|2] A particle starts at 1 and follows Brownian motion. What is the chance that it reaches 10 before 0, and how long does it take on average to reach one of them?
$1/10$. The time is (distance to each side multiplied): $1 \times 9 = 9$.
:::

:::qa [Stochastic calculus|3] What is the variance of the area under a Brownian path, $\int_0^1 W_t\,dt$?
$\int_0^1\int_0^1 \min(s,t)\,ds\,dt = \frac13$. It is normal, with mean 0. A check: it must be less than 1, the variance of $W_1$, because the path is near 0 early on.
:::

:::qa [Stochastic calculus|3] Given $W_1 = 0$, what are the mean and the variance of $W_{1/2}$?
Use the regression formula: mean $\frac{1/2}{1} \times 0 = 0$. Variance $\frac12 - \frac{(1/2)^2}{1} = \frac14$. A path that is fixed at both ends is a **Brownian bridge**, with variance $t(1-t)$: widest in the middle.
:::

:::qa [Stochastic calculus|3] Brownian motion with drift $-m$ per unit of time, with $m > 0$. What is the chance that it ever reaches $+a$?
$e^{-2ma}$. Use $e^{\theta X_t}$ and choose $\theta$ so that it is a martingale: $-m\theta + \theta^2/2 = 0$ gives $\theta = 2m$. It starts at 1. If the level is reached, it equals $e^{2ma}$, and otherwise it goes to 0. So $1 = P \times e^{2ma}$.
:::

:::keys Key takeaways
- Variance grows with time, distance with its square root. Covariance is $\min(s,t)$.
- Three martingales give you probabilities and times without integration.
- Mirror: the chance of touching is twice the chance of ending above.
- Itô: $(dW)^2 = dt$, so curvature earns half its size.
:::

## References

1. Glassdoor. [Jane Street quantitative trader review](https://www.glassdoor.com/Interview/Jane-Street-Interview-E255549-RVW86461521.htm). An April 2026 candidate reports many expectation and game questions, and little need for specific results about stochastic processes.
