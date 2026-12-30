eb: Applied · 7 of 7
title: Simulation and sampling
lead: Coding interviews ask you to generate randomness, and hard probability becomes easy once you can simulate it. This page covers the standard algorithms, each short enough to write on a whiteboard, with the proof you will be asked for.
meta: Runnable: samplers.py, montecarlo.py, metropolis.py
---
## The question behind this page

"You have a function that returns 1 to 5 uniformly. Write one that returns 1 to 7." Or: "pick one random line from a file too large for memory, in a single pass." Both take five lines. The interviewer cares about whether you can *prove* the result is uniform.

## The toolbox

| Task | Method | Key idea |
|---|---|---|
| Build a uniform from another uniform | Rejection | Make equally likely cells, discard the extras |
| Sample from any distribution with a known inverse CDF | Inverse transform | $F^{-1}(U)$ has distribution $F$ |
| Sample from a strange shape | Accept-reject | Throw darts under an envelope |
| One pass over a stream | Reservoir sampling | Keep the new item with chance $k/i$ |
| Shuffle | Fisher-Yates | Swap each position with a random later one |
| Weighted choice, many times | Prefix sums or alias table | Binary search, or constant time |
| Estimate a rare event | Importance sampling | Sample where it matters, then reweight |
| Sample a posterior | MCMC | A random walk that favours likely values |

```python samplers.py
import numpy as np, random
from collections import Counter
random.seed(3); rng = np.random.default_rng(3)

def rand5(): return random.randint(1, 5)

def rand7():
    while True:
        cell = 5 * (rand5() - 1) + rand5()          # uniform on 1..25
        if cell <= 21: return (cell - 1) % 7 + 1    # keep 21 = 3 x 7 cells, retry on 22..25

def reservoir(stream, k):
    kept = []
    for i, item in enumerate(stream, 1):
        if i <= k: kept.append(item)
        elif random.random() < k / i: kept[random.randrange(k)] = item
    return kept

def shuffle(a):
    for i in range(len(a) - 1):
        j = random.randrange(i, len(a)); a[i], a[j] = a[j], a[i]
    return a

def in_circle():
    """Uniform point in a unit disc: the radius needs a square root."""
    r, t = np.sqrt(rng.random()), 2 * np.pi * rng.random()
    return r * np.cos(t), r * np.sin(t)

N = 70_000
c = Counter(rand7() for _ in range(N)); print("rand7 shares      ", [round(c[i] / N, 3) for i in range(1, 8)])
c = Counter(x for _ in range(N // 2) for x in reservoir(range(10), 3)); print("reservoir, 3 of 10", [round(c[i] / (N // 2), 3) for i in range(10)])
c = Counter(tuple(shuffle([1, 2, 3])) for _ in range(N)); print("shuffle, 6 orders ", sorted(round(v / N, 3) for v in c.values()))
r = np.array([np.hypot(*in_circle()) for _ in range(20000)]); print("disc: share within half the radius", round(np.mean(r < .5), 3), "(area says 0.25)")
e = -np.log(rng.random(100_000)) / 2; print("exponential, rate 2: mean", round(e.mean(), 3), " P(X > 1)", round(np.mean(e > 1), 3), "vs", round(np.exp(-2), 3))
```

### The proofs, in the words you would use

**rand7.** The pair of calls has 25 equally likely outcomes. I keep 21, three for each target. *Given* that I keep one, each target has probability 3/21 = 1/7. The chance of keeping is 21/25, so I need 25/21 pairs on average, or 2.38 calls.

**Reservoir sampling.** Claim: after $i$ items, each is in the reservoir with probability $k/i$. The new item enters with probability $k/i$ by construction. An older item was there with probability $k/(i-1)$, and survives unless the new item enters *and* hits its slot, which has probability $\frac{k}{i}\cdot\frac1k = \frac1i$. So its probability is $\frac{k}{i-1}\cdot\frac{i-1}{i} = \frac{k}{i}$. The claim holds by induction.

**Fisher-Yates.** Position 1 gets any of $n$ items equally, position 2 any of the remaining $n-1$, and so on: $n!$ equally likely paths, one for each order. The common bug, swapping with *any* position rather than a later one, has $n^n$ paths, which cannot divide evenly into $n!$ orders for $n > 2$. So it is biased.

**The disc.** Area grows with the square of the radius, so $P(R \le r) = r^2$, and the inverse is $\sqrt U$. Without the square root, points bunch at the centre.

## Monte Carlo: averages as answers

To estimate $E[g(X)]$, draw many $X$ and average $g(X)$. The error is $\sigma/\sqrt n$, *whatever the number of dimensions*, which is why it beats grids for complicated problems. The weakness is that each extra digit costs 100 times more samples.

```python montecarlo.py
import numpy as np
from scipy import stats
rng = np.random.default_rng(61); n = 100_000

# Rare event: P(Z > 4.5) for a standard normal. Truth is about 3.4 in a million.
truth = stats.norm.sf(4.5)
plain = rng.normal(size=n) > 4.5
x = rng.normal(4.5, 1, n)                                     # sample around the rare region...
w = np.exp(-4.5 * x + 4.5**2 / 2)                             # ...and undo it: density ratio
imp = (x > 4.5) * w
print(f"truth                {truth:.3e}")
print(f"plain Monte Carlo    {plain.mean():.3e}   ({plain.sum()} hits in {n:,})")
print(f"importance sampling  {imp.mean():.3e}   standard error {imp.std() / np.sqrt(n):.1e}")

# Variance reduction on E[exp(U)], truth e - 1
u = rng.random(n)
g = np.exp(u); anti = (np.exp(u) + np.exp(1 - u)) / 2
theta = np.cov(g, u)[0, 1] / u.var(); ctrl = g - theta * (u - 0.5)
for name, v in {"plain": g, "antithetic pairs": anti, "control variate": ctrl}.items():
    print(f"{name:18} {v.mean():.5f}   variance {v.var():.5f}")
print("truth             ", round(np.e - 1, 5))
```

- **Importance sampling** weights each draw by (true density / sampling density). It turned an event that plain sampling almost never sees into an accurate estimate. If the weights are very uneven, a few draws dominate, so check the effective sample size $(\sum w)^2/\sum w^2$.
- **Antithetic pairs** use $U$ and $1-U$ together so their errors cancel. Each pair costs two evaluations, so halve the gain when you compare.
- **Control variates** subtract a related quantity whose mean you know. This is the same formula as [CUPED](#ab-advanced).

## MCMC in fifteen lines

When you can only compute a density up to a constant, which is the usual case for a posterior, run the **Metropolis** algorithm.

:::flow One step of Metropolis.
n a b 15 30 160 64 | Current x | | Where the walk stands now. Record it as a sample at every step.
n b b 215 30 160 64 | Propose x' | x + random step | A symmetric proposal, such as a normal step.
n c a 415 30 160 64 | Ratio | r = p(x') / p(x) | The unknown constant cancels, which is why this works for posteriors.
n d t 615 15 130 42 | Move to x' | | If r is above 1 always move; otherwise move with probability r.
n e r 615 80 130 42 | Stay at x | | Recording x again is essential. Skipping repeats is the classic bug.
e a b
e b c
e c d
e c e
:::

```python metropolis.py
import numpy as np
from scipy import stats
rng = np.random.default_rng(67)

k, n = 9, 200                                                   # 9 conversions from 200 visitors
def log_post(p):                                                # prior Beta(6, 114), constant ignored
    return -np.inf if not 0 < p < 1 else (6 - 1 + k) * np.log(p) + (114 - 1 + n - k) * np.log(1 - p)

def run(step, x=0.2, N=40_000):
    out = np.empty(N); acc = 0; lp = log_post(x)
    for i in range(N):
        y = x + rng.normal(0, step); ly = log_post(y)
        if np.log(rng.random()) < ly - lp: x, lp, acc = y, ly, acc + 1
        out[i] = x                                              # record even when we stayed
    return out[2000:], acc / N                                  # drop the warm-up

exact = stats.beta(6 + k, 114 + n - k)
print(f"exact      mean {exact.mean():.4f}   95% {exact.ppf(.025):.4f} to {exact.ppf(.975):.4f}")
for step in (0.0005, 0.03, 1.0):
    s, acc = run(step); r = np.corrcoef(s[:-1], s[1:])[0, 1]
    print(f"step {step:<6} mean {s.mean():.4f}   95% {np.quantile(s, .025):.4f} to {np.quantile(s, .975):.4f}   accepted {acc:4.0%}   lag-1 autocorrelation {r:.3f}")
```

Too small a step accepts nearly everything and hardly moves. Too large a step is rejected nearly always. The middle one explores well. Acceptance between roughly 20% and 50% is a common target for this simple version.

**Why does it converge to the right distribution?** The accept rule gives **detailed balance**: $p(x)P(x \to y) = p(y)P(y \to x)$, so the flow between any two points is equal and $p$ is the stationary distribution. **Gibbs sampling** updates one variable at a time from its conditional distribution. **Hamiltonian Monte Carlo** uses gradients to take long, sensible steps, and is what Stan and PyMC run.

:::say Say it in the interview: "how would you verify your analytical answer?"
"I'd simulate it. I write a function that plays the game once and returns 1 if the event happened, run it a million times, and compare the average with my formula. The standard error is at most 0.5 over root a million, or 0.05 points, so agreement to three decimals is convincing. If they disagree, I shrink the problem until I can list every outcome by hand and see which is wrong. It's usually my reading of the question."
:::

## Worked by hand

### Simulation in three sentences

Write code that plays the game **once** and says yes or no. Run it many times. The share of yes answers is your probability.

```python first_sim.py
import random
random.seed(5)

def play_once():
    """Two dice: is the sum 9 or more?"""
    return random.randint(1, 6) + random.randint(1, 6) >= 9

for n in (10, 100, 10_000, 1_000_000):
    share = sum(play_once() for _ in range(n)) / n
    print(f"{n:>9,} games: {share:.4f}")
print("exact answer: 10/36 =", round(10 / 36, 4))
```

With few games the answer jumps around. The typical error is $\sqrt{p(1-p)/n}$: about 14 points with 10 games, and 0.04 points with a million.

### Turn a uniform number into anything

Your computer gives uniform numbers between 0 and 1. You want weather: sunny 50%, cloudy 30%, rainy 20%.

```text Lay the probabilities side by side on a line from 0 to 1
0 ------------ 0.5 -------- 0.8 ----- 1
     sunny         cloudy      rainy

Draw 0.37 -> sunny       Draw 0.62 -> cloudy       Draw 0.91 -> rainy
```

A wider stretch catches more numbers, exactly in proportion. The points 0.5, 0.8, 1 are the CDF, so you are reading the CDF backwards. That is the **inverse transform**. For an exponential wait with mean 10 minutes, the same idea gives $-10\ln(U)$: a draw of 0.5 becomes 6.9 minutes.

### Rejection sampling with a dartboard

You want random points in a circle, but can only throw at a square. Throw at the square, and ignore every dart that lands outside the circle. The darts that remain are spread evenly over the circle, because each spot in the square was equally likely.

The circle covers $\pi/4 = 78.5\%$ of the square, so you waste about one dart in five. In 10 dimensions, a ball fills only 0.25% of its box, and you would waste 399 of every 400. That is why other methods exist.

### The first steps of a Metropolis walk

Target: value A should appear three times as often as value B.

```text Rule: propose the other value. Better? Always move. Worse? Move with probability 1/3.
Step 1   at B    propose A    better                      -> move to A
Step 2   at A    propose B    worse, draw 0.72 > 0.33     -> stay at A     (write A again)
Step 3   at A    propose B    worse, draw 0.15 < 0.33     -> move to B
Step 4   at B    propose A    better                      -> move to A
Record: A, A, B, A                   already 3 to 1. In the long run it is exact.
```

You never needed the probabilities 75% and 25%, only their *ratio*. In real problems the ratio is easy and the probabilities are impossible, which is why this method is so useful.

### Reservoir sampling with three names

Keep one name at random from a list whose length you do not know.

```text Follow the rule: the i-th name replaces the kept one with probability 1/i
Asha arrives     keep Asha (probability 1)
Ravi arrives     swap with probability 1/2
Meera arrives    swap with probability 1/3

P(Meera kept) = 1/3
P(Ravi kept)  = 1/2 x 2/3 = 1/3        he entered, then survived Meera
P(Asha kept)  = 1/2 x 2/3 = 1/3        she survived both
```

## Going deeper

### Proving the inverse transform and accept-reject

**Inverse transform.** $P(F^{-1}(U) \le x) = P(U \le F(x)) = F(x)$. That is the whole proof.

**Accept-reject.** To sample density $f$ using draws from $g$, find $M$ with $f(x) \le M g(x)$ everywhere. Draw $x$ from $g$ and accept with probability $\frac{f(x)}{Mg(x)}$. The density of accepted values is proportional to $g(x)\cdot\frac{f(x)}{Mg(x)} \propto f(x)$. The acceptance rate is $1/M$. In many dimensions $M$ grows exponentially, which is why we need MCMC.

### The best importance sampling distribution

The variance is smallest when you sample in proportion to $|g(x)|\,p(x)$. You cannot normalise that, but it tells you the aim: put draws where value × probability is large. The danger is a proposal with **lighter tails** than the target. Then the weights are unbounded, the variance may be infinite, and the estimate looks stable until one draw ruins it.

```python is_failure.py
import numpy as np
from scipy import stats
rng = np.random.default_rng(137); n = 10_000
target = stats.t(3)                                              # heavy tails; true E[X^2] = 3
def est(q, draw):
    x = draw(); w = target.pdf(x) / q.pdf(x)
    return np.mean(w * x ** 2), w.sum() ** 2 / (w ** 2).sum()
for name, q in {"proposal N(0,1), light tails": stats.norm(0, 1), "proposal t with 2 df, heavy": stats.t(2)}.items():
    r = np.array([est(q, lambda: q.rvs(n, random_state=rng)) for _ in range(200)])
    print(f"{name:30} median estimate {np.median(r[:, 0]):.2f}   middle 90%: {np.quantile(r[:, 0], .05):.2f} to {np.quantile(r[:, 0], .95):.2f}   smallest effective n {r[:, 1].min():,.0f}")
```

The light-tailed proposal is badly wrong most of the time and gives no warning by itself. Always print the effective sample size.

### Diagnosing MCMC

| Check | What it compares | Rule |
|---|---|---|
| $\hat R$ | Variance between chains with variance within them | Below about 1.01 |
| Effective sample size | $N/(1 + 2\sum\rho_k)$ | 400 or more for stable intervals |
| Trace plot | Chains over time | They look like overlapping noise |
| Divergences (HMC) | Steps that went numerically wrong | Zero; otherwise reparameterise |

```text Example: how many draws are 40,000 worth?
Lag-1 autocorrelation 0.644, falling geometrically (as in the step 0.03 run above)
ESS = N x (1 - r)/(1 + r) = 40,000 x 0.356/1.644 = 8,660
For step 0.0005, with r = 0.9999:   40,000 x 0.0001/1.9999 = 2 independent draws
```

**A hierarchical model that will not mix** often has a funnel: when the group-level spread is small, the group effects are squeezed together, and no single step size suits both regions. Write $\theta_j = \mu + \tau z_j$ with $z_j \sim N(0,1)$ (the non-centred form), and it usually disappears.

### Detailed balance, checked on two states

```text Example: target p(A) = 0.75, p(B) = 0.25, always propose the other state
From B: ratio 0.75/0.25 = 3, always accept        P(B -> A) = 1
From A: ratio 0.25/0.75 = 1/3                     P(A -> B) = 1/3
Flow A to B:  0.75 x 1/3 = 0.25
Flow B to A:  0.25 x 1   = 0.25        equal, so (0.75, 0.25) stays put
```

If proposals are not symmetric, multiply the ratio by $q(x \mid x')/q(x' \mid x)$. This is the **Hastings** correction. Forgetting it, for example when you propose on a log scale, silently gives the wrong distribution.

### Quasi-random points

Independent points clump and leave gaps. **Sobol** or **Halton** sequences spread evenly, and for smooth problems in moderate dimensions the error falls almost like $1/n$ rather than $1/\sqrt n$. Scramble them and repeat a few times to get an error bar. The same idea makes quasi-random search better than a grid for tuning hyperparameters: every point tests a new value of every parameter.

### How many simulations are enough?

For a proportion near $p$, $SE = \sqrt{p(1-p)/n}$. To check that a test has a 5% false alarm rate, 1,000 simulations give ±1.4 points, too coarse to tell 5% from 6%. Use 10,000 for ±0.4. For a rare probability, plan by hits: 100 hits give about 20% relative precision at 95% confidence, and 10,000 hits give 2%.

## Traps

- **`rand() % n`** is biased unless the generator's range is a multiple of $n$.
- **Same seed in parallel workers** gives identical "independent" samples. Spawn separate streams.
- **Reading MCMC draws as independent.** Use the effective sample size.
- **Random numbers for security** need a cryptographic generator, not a statistical one.

## Practice

:::qa [Simulation|1] Estimate pi with random numbers. How many points do you need for two correct decimals?
Draw points in the unit square. The share inside the quarter circle estimates $\pi/4$. The standard error of $4\hat p$ is $4\sqrt{0.785 \times 0.215/n} = 1.64/\sqrt n$. For an error below 0.005 with 95% confidence, $1.96 \times 1.64/\sqrt n < 0.005$, so $n \approx 415{,}000$.
:::

:::qa [Simulation|2] You have a coin with $P(H) = 0.5$. Simulate an event with probability 1/3. And one with probability $1/\pi$?
For 1/3: flip twice. HH counts as success, HT and TH as failure, and TT means retry. Given that you stop, success is 1/3. For any $p$, write $p$ in binary and flip once per digit, comparing your random bits with those of $p$. At the first difference you know whether your number is below $p$. This takes 2 flips on average, whatever $p$ is.
:::

:::qa [Simulation|2] How do you sample proportionally to weights in one pass over a stream?
For each item draw $u$ uniform and compute the key $u^{1/w}$. Keep the $k$ largest keys in a heap (Efraimidis and Spirakis). For $k = 1$ it is equivalent to keeping the item with the smallest exponential with rate $w$, and that minimum is item $i$ with probability $w_i/\sum w$.
:::

:::qa [Simulation|3] What is the Gumbel-max trick and where is it used?
Adding independent Gumbel noise, $-\ln(-\ln U)$, to each logit and taking the arg max samples exactly from the softmax distribution. It turns sampling into a maximisation, which is handy for sampling tokens in log space and for drawing $k$ without replacement (take the top $k$). Replacing the arg max with a softmax gives a differentiable approximation, used to train models with discrete choices.
:::

:::keys Key takeaways
- Rejection: conditional on keeping, everything is uniform.
- Reservoir sampling keeps item $i$ with probability $k/i$. Know the induction.
- Monte Carlo error falls like $1/\sqrt n$. Use importance sampling for rare events.
- MCMC needs only ratios of densities. Record repeats, and check mixing.
:::

## References

1. Blitzstein and Hwang. [Introduction to Probability](http://probabilitybook.net). Chapter 12, "Markov chain Monte Carlo", develops Metropolis-Hastings and Gibbs sampling.
2. NumPy. [Parallel random number generation](https://numpy.org/doc/stable/reference/random/parallel.html). How to spawn independent streams.
