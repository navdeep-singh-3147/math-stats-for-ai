eb: Probability · 7 of 8
title: Random walks, Markov chains, Poisson processes
lead: Randomness that unfolds over time. These models answer "will we go broke", "where will users end up", "how many will arrive", and they are the core of quant interviews.
meta: Runnable: churn_chain.py | 1 simulator
---
## The question behind this page

You play a game with a 49% chance to win ₹1 and a 51% chance to lose ₹1. You start with ₹50 and stop at ₹100 or at zero. What is your chance of doubling? It feels close to 49%. It is 12%.

## Markov chains: only the present matters

A **Markov chain** moves between states, and the chance of the next state depends only on the current one. You describe it with a **transition matrix** $P$, in which row $i$ lists the probabilities of moving from $i$ to every state. Each row sums to 1.

:::flow A subscription as a Markov chain, with monthly probabilities.
n a t 40 60 160 60 | Active | 85% stay | Paying and using the product. Each month 85% remain active, 10% go quiet, 5% cancel.
n d a 310 60 160 60 | Dormant | 60% stay | Paying but not using. 25% come back, 60% stay dormant, 15% cancel.
n c r 580 60 150 60 | Cancelled | 100% stay | An absorbing state: once entered, never left.
e a d 10%
e d c 15%
:::

Two arrows are left out of the picture for clarity: dormant to active (25%), and active straight to cancelled (5%).

Three questions cover nearly everything you will be asked.

1. **Where will things be after $k$ steps?** Multiply by the matrix $k$ times: $\pi_k = \pi_0 P^k$.
2. **How long until an absorbing state?** First-step equations, as for coin flips. In matrix form, $t = (I - Q)^{-1}\mathbf 1$, where $Q$ is the part of $P$ between non-absorbing states.
3. **What is the long-run share of time in each state?** Solve $\pi = \pi P$. This is the **stationary distribution**. It exists and is reached from anywhere if the chain is connected and does not cycle with a fixed period.

```python churn_chain.py
import numpy as np
P = np.array([[0.85, 0.10, 0.05],        # active
              [0.25, 0.60, 0.15],        # dormant
              [0.00, 0.00, 1.00]])       # cancelled

start = np.array([1.0, 0, 0])
for k in (1, 6, 12):
    print(f"after {k:2} months:", np.round(start @ np.linalg.matrix_power(P, k), 3))

Q = P[:2, :2]
life = np.linalg.inv(np.eye(2) - Q) @ np.ones(2)
print("expected months until cancel: from active %.1f, from dormant %.1f" % tuple(life))

# If a win-back campaign lifts dormant -> active from 25% to 35%
Q2 = np.array([[0.85, 0.10], [0.35, 0.50]])
print("with win-back, from active: %.1f months" % (np.linalg.inv(np.eye(2) - Q2) @ np.ones(2))[0])
```

By hand, the first-step equations are $A = 1 + 0.85A + 0.10D$ and $D = 1 + 0.25A + 0.60D$. Solving them gives $A = 14.3$ months and $D = 11.4$. The win-back campaign adds about 0.7 months of lifetime per customer, which you can compare with its cost.

PageRank is the stationary distribution of a random surfer. Language models before neural networks were Markov chains over words. MCMC, on the [Simulation](#monte-carlo) page, builds a chain on purpose so that its stationary distribution is the one you want to sample.

## Random walks and gambler's ruin

A **random walk** adds an independent step each time. After $n$ fair ±1 steps, the average position is 0 and the standard deviation is $\sqrt n$. It drifts away from the start, but slowly.

**Gambler's ruin** puts a floor at 0 and a target at $N$. Starting from $i$, with win probability $p$ and $q = 1 - p$:

$$P(\text{reach } N \text{ before } 0) = \begin{cases} \dfrac{i}{N} & p = \tfrac12 \\[2mm] \dfrac{1 - (q/p)^i}{1 - (q/p)^N} & p \ne \tfrac12 \end{cases}$$

```text Example: the opening question
p = 0.49, i = 50, N = 100      q/p = 0.51/0.49 = 1.0408
(1.0408^50 - 1) / (1.0408^100 - 1) = (7.39 - 1) / (54.6 - 1) = 0.119

Now bet all ₹50 at once instead:   0.49.
Small bets give the house edge time to work. With a bad game, bet big and leave.
```

:::sim ruinSim | Simulator · Gambler's ruin | a small edge, applied many times
:::

The expected duration of the fair game is $i(N - i)$: from 50 to 0 or 100 takes 2,500 bets on average.

## Martingales: fair games and the stopping trick

A **martingale** is a process whose expected next value equals its current value: a fair game. The **optional stopping theorem** says that if you stop by a sensible rule (bounded, or with bounded wealth), your expected value at the stop equals your starting value. No betting system beats a fair game.

This turns hard questions into one line.

```text Example: ruin in a fair game, without solving a recursion
Your wealth is a martingale, starting at i. You stop at 0 or N.
i = E[wealth at stop] = N x P(reach N) + 0 x P(ruin)
P(reach N) = i / N

How long does it take?  (position² - time) is also a martingale. Start at 0, stop at -a or +b.
P(hit b) = a/(a+b), so E[T] = E[position²] = a² · b/(a+b) + b² · a/(a+b) = ab
```

It also solves pattern waiting times. For HTH, a fair casino where a new gambler bets ₹1 on the pattern at every flip shows that the expected time is the sum of $2^k$ over each length $k$ where the pattern's start matches its end: HTH overlaps with itself at lengths 1 and 3, so $2 + 8 = 10$ flips. HHH gives $2 + 4 + 8 = 14$, and HTT gives $8$.

## Poisson processes

Events arrive one at a time, independently, at a constant average rate $\lambda$. Four facts answer most questions:

1. The count in a window of length $t$ is Poisson with mean $\lambda t$.
2. Gaps between events are independent and exponential with mean $1/\lambda$.
3. **Merging and splitting** independent streams gives Poisson streams. Rates add, or are multiplied by the share.
4. Given that $n$ events happened in a window, their times are $n$ independent uniform points.

```text Example: riders and drivers
Riders request at 12 per hour, drivers become free at 8 per hour, independent Poisson.
P(next event is a rider)          12 / (12 + 8) = 0.6
P(next three events are riders)   0.6³ = 0.216
Expected time to the next event   60 / 20 = 3 minutes
P(no driver in 15 minutes)        e^(-8 x 0.25) = e^(-2) = 13.5%
```

### Queues: why 95% busy means long waits

For one server with Poisson arrivals at rate $\lambda$ and exponential service at rate $\mu$ (an M/M/1 queue), let the utilisation be $\rho = \lambda/\mu$. The average time in the system is

$$W = \frac{1}{\mu - \lambda} = \frac{1/\mu}{1 - \rho}$$

At 50% busy, requests take twice their service time. At 90%, ten times. At 95%, twenty times. **Little's law**, $L = \lambda W$, links the average number in the system to the arrival rate and the average time, and holds for any stable queue. Both appear in ML system design rounds when you size a model server.

## Brownian motion, briefly

Shrink the steps of a random walk and speed them up, and you get **Brownian motion** $W_t$: continuous, with $W_t - W_s$ normal, mean 0 and variance $t - s$, independent over separate intervals. Quant interviews ask for three facts.

- $\mathrm{Cov}(W_s, W_t) = \min(s, t)$.
- **Reflection principle:** $P(\max_{s \le t} W_s \ge a) = 2P(W_t \ge a)$. After first touching $a$, the path is equally likely to end above or below it.
- Volatility scales with $\sqrt{t}$. A daily volatility of 1% is $1\% \times \sqrt{252} \approx 15.9\%$ a year.

:::say Say it in the interview: "what is a Markov chain and where would you use one?"
"It is a model of something that moves between states, where the next move depends only on where it is now. I would use one for customer lifecycle: active, dormant, cancelled. From the monthly transition rates I can compute expected lifetime and see which transition is worth improving. The assumption to check is that history does not matter. If a customer dormant for six months is less likely to return than one dormant for one, I would split dormant into several states."
:::

## Worked by hand

### Two days of weather, by hand

After a sunny day, tomorrow is sunny with probability 0.8. After a rainy day, sunny with probability 0.4. **Today is sunny. What is the chance that the day after tomorrow is sunny?**

```text Add up the two routes
Sunny -> Sunny -> Sunny    0.8 x 0.8 = 0.64
Sunny -> Rainy -> Sunny    0.2 x 0.4 = 0.08
Total                                  0.72
```

Multiplying the transition matrix by itself does this sum for every pair of states at once. Keep going, and the starting day matters less and less.

| Days ahead | Sunny if today is sunny | Sunny if today is rainy |
|---|---|---|
| 1 | 0.800 | 0.400 |
| 2 | 0.720 | 0.560 |
| 3 | 0.688 | 0.624 |
| 5 | 0.670 | 0.660 |
| Long run | 0.667 | 0.667 |

**Finding 0.667 directly.** In the long run, the days that switch from sunny to rainy must balance those that switch back: $0.2s = 0.4(1-s)$, so $s = 2/3$.

### Expected lifetime, by hand

A user on a free trial each week either subscribes (30%), leaves (20%), or stays on trial (50%). **How long does the trial last, and what share subscribes?**

```text One equation for each question
Weeks:       E = 1 + 0.5 E            ->  E = 2 weeks
Subscribes:  p = 0.3 + 0.5 p          ->  p = 0.6

A shortcut for p: when the user finally moves, it is 30 against 20, so 30/50 = 60%.
```

"1 +" counts the week you are living through now. The rest is what happens if you are still there.

### Gambler's ruin with small numbers

You have ₹2, stop at ₹4 or ₹0, and win each ₹1 bet with probability 0.4.

```text Write one line for each amount
h1 = 0.4 h2                  from ₹1 a loss means ruin
h2 = 0.4 h3 + 0.6 h1
h3 = 0.4 x 1 + 0.6 h2        from ₹3 a win means done

Put h1 and h3 into the middle line:
h2 = 0.4 (0.4 + 0.6 h2) + 0.6 (0.4 h2) = 0.16 + 0.48 h2
h2 = 0.16 / 0.52 = 30.8%

Formula: r = 0.6/0.4 = 1.5     (1.5² - 1)/(1.5⁴ - 1) = 1.25/4.0625 = 30.8%
Betting the whole ₹2 at once:  40%
```

### A Poisson process question in four parts

**Messages arrive at 6 per hour.**

```text Solution
Expected in 20 minutes                6 x 1/3                   = 2
P(none in 20 minutes)                 e^(-2)                    = 13.5%
Average wait for the next one         60/6                      = 10 minutes
You already waited 15 minutes.
   How much longer on average?        still 10 minutes          (no memory)
A third are urgent. Urgent rate?      6 x 1/3                   = 2 per hour
P(at least one urgent in an hour)     1 - e^(-2)                = 86.5%
```

## Going deeper

### Solving gambler's ruin yourself

:::walk
1. Let $h_i$ be the chance of reaching $N$ from $i$. One step ahead: $h_i = p\,h_{i+1} + q\,h_{i-1}$.
2. Rewrite as differences: $h_{i+1} - h_i = \frac qp (h_i - h_{i-1})$. Each step's gain is the previous one times $q/p$.
3. With $d = h_1 - h_0 = h_1$, sum the geometric series: $h_i = d\,\frac{1-(q/p)^i}{1-(q/p)}$.
4. Use $h_N = 1$ to find $d$. The terms cancel to give $\frac{1-(q/p)^i}{1-(q/p)^N}$.
:::

### Classifying states

| Term | Meaning | Example |
|---|---|---|
| Irreducible | Every state can be reached from every other | Weather |
| Periodic | Returns happen only at multiples of some number | A walk that alternates even and odd |
| Transient | You may leave and never come back | "Active" when cancelling is permanent |
| Recurrent | You return with certainty | Any state of a finite connected chain |

A finite chain that is irreducible and aperiodic has exactly one stationary distribution, and reaches it from any start. The mean time to return to state $i$ is $1/\pi_i$.

```text Example: use the return time directly
A page's stationary share under a random surfer is 0.002.
The surfer comes back to it every 1/0.002 = 500 clicks on average.

A knight moves at random on a chessboard, starting in a corner. Expected moves to return?
For a random walk on a graph, π_i = (moves available at i) / (sum over all squares).
Corner: 2 moves.  Whole board: 336.   Return time = 336/2 = 168 moves.
```

### How quickly does it settle?

The second-largest eigenvalue of $P$, in absolute size, sets the speed. Distance from the stationary distribution shrinks by that factor each step. For the sunny/rainy chain in the practice section, the eigenvalues are 1 and 0.4, so after 5 days the starting weather matters only $0.4^5 = 1\%$. PageRank's damping factor of 0.85 guarantees that this value is at most 0.85, which is why it converges in a few dozen steps.

### Checking the Markov assumption

Compare the chance of the next state given the current one, with the chance given the last two. If "dormant, came from active" and "dormant, came from dormant" have different return rates, one step of memory is not enough. The usual fix is to **enlarge the state** until the future depends only on it, for example by splitting dormant into "1 month" and "2 or more".

### Deriving the Poisson process facts

The first gap exceeds $t$ exactly when no events fall in $[0,t]$, so $P(T > t) = e^{-\lambda t}$, which is exponential. Because separate intervals are independent, the process starts afresh after each event, so the gaps are independent too. Given one event in $[0, t]$, the chance that it came before $s$ is

$$\frac{P(1\text{ in }[0,s])\,P(0\text{ in }[s,t])}{P(1\text{ in }[0,t])} = \frac{\lambda s e^{-\lambda s}\cdot e^{-\lambda(t-s)}}{\lambda t e^{-\lambda t}} = \frac st$$

That is uniform, which explains the "arrival times are uniform given the count" trick.

### Queues with uneven service times

The M/M/1 formula assumes exponential service. For any service-time distribution (M/G/1), the mean wait before service starts is

$$W_q = \frac{\rho}{1-\rho}\cdot\frac{1 + c^2}{2}\cdot\frac1\mu$$

where $c$ is the standard deviation of the service time over its mean. Fixed service times ($c=0$) halve the wait compared with exponential ones ($c=1$).

```text Example: an LLM endpoint at 80% load, mean service time 2 seconds
All requests alike (c = 0)              0.8/0.2 x 0.5 x 2 = 4 s waiting
Exponential (c = 1)                     0.8/0.2 x 1.0 x 2 = 8 s
A few very long generations (c = 3)     0.8/0.2 x 5.0 x 2 = 40 s
Same average load. Moving long requests to their own queue is worth more than another server.
```

### Itô's lemma in one paragraph

For Brownian motion, $(dW)^2$ behaves like $dt$ and does not vanish. So for a function $f(W, t)$, the usual chain rule gains an extra term: $df = f_t\,dt + f_W\,dW + \frac12 f_{WW}\,dt$. If a price follows $dS = \mu S\,dt + \sigma S\,dW$, then $d(\ln S) = (\mu - \frac{\sigma^2}{2})dt + \sigma\,dW$. The typical growth rate is lower than the average by $\sigma^2/2$, called **volatility drag**. A stock that gains 50% and then loses 50% has an average return of zero and is down 25%.

## Traps

- **Assuming the walk returns quickly.** A fair one-dimensional walk returns to its start with probability 1, but the expected time to return is infinite. In three dimensions it returns only about 34% of the time.
- **Applying optional stopping to a doubling strategy.** "Double after each loss until you win" seems to break the theorem. It needs unlimited money and time, which violates its conditions.
- **Using a stationary distribution with absorbing states.** Eventually everyone cancels. Ask for lifetimes instead.
- **Assuming a constant rate.** Traffic has daily cycles. Use a rate $\lambda(t)$ that varies with time.

## Practice

:::qa [Processes|1] Customers arrive at 10 per hour as a Poisson process. What is the chance of a 15-minute gap with no arrivals?
$e^{-10 \times 0.25} = e^{-2.5} = 8.2\%$.
:::

:::qa [Processes|2] An ant starts at a corner of a cube and moves to a random neighbouring corner each minute. How long until it reaches the opposite corner?
10 minutes. Group corners by distance from the target: 3 (start), 2, 1, 0. $E_3 = 1 + E_2$. $E_2 = 1 + \frac23 E_1 + \frac13 E_3$. $E_1 = 1 + \frac13(0) + \frac23 E_2$. Solving gives $E_1 = 7$, $E_2 = 9$, $E_3 = 10$. Grouping by symmetry turns 8 states into 3.
:::

:::qa [Processes|2] It is sunny or rainy. After sun, tomorrow is sunny 80% of the time. After rain, sunny 40%. What share of days is sunny in the long run?
In balance, the flow out of sun equals the flow in: $0.2 s = 0.4 (1 - s)$, so $s = 2/3$. Checking flows between two states is quicker than solving the matrix equation.
:::

:::qa [Processes|3] You and I alternately flip a coin until someone gets heads, and you go first. What is your chance of winning? What if there are three players?
You win now with probability 1/2. Otherwise both of us must get tails (1/4) for you to be back where you started: $w = \frac12 + \frac14 w$, so $w = 2/3$. With three players each one is half as likely to win as the player before, so the chances are $4/7$, $2/7$ and $1/7$. That ratio argument is quicker than solving an equation for each player.
:::

:::qa [Processes|3] A drunk man is 1 step from a cliff. He steps toward it with probability 1/3 and away with probability 2/3. What is the chance he ever falls?
Let $x$ be the chance of ever moving one step closer. $x = \frac13 + \frac23 x^2$, because after a step away he must come closer twice. The roots are 1 and 1/2. As he drifts away on average, the answer is 1/2. In general it is $q/p$ when $p > q$.
:::

:::keys Key takeaways
- Define the state as exactly what the future depends on, then write one-step equations.
- A small negative edge is nearly certain ruin over many bets.
- Fair game plus sensible stopping: expected end equals start.
- Queue delay grows like $1/(1-\rho)$, so high utilisation is expensive.
:::

## References

1. Blitzstein and Hwang. [Introduction to Probability](http://probabilitybook.net). Chapter 11 (Markov chains) and Chapter 13 (Poisson processes).
2. Exponent. [Quant researcher interview guide](https://www.tryexponent.com/blog/quant-researcher-interview-guide). 2026. Built from candidate reports; probability and statistics is one of its six question areas.
