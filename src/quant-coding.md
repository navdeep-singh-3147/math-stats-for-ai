eb: Trading firms · 10 of 12
title: Coding rounds at trading firms
lead: Ordinary algorithm questions, plus a kind you rarely see elsewhere: simulate a game, find its value exactly, update a statistic one number at a time, and handle an order book. Eight problems, solved and run.
meta: Runnable: eight programs
---
## The question behind this page

"Write a program that finds the value of this dice game. Now make it exact. Now make it fast." The three steps test different things: can you turn words into code, do you know dynamic programming, and do you know what is slow?

Coding appears from the first test at HRT [[1]], and candidates report a medium to hard problem at Citadel [[2]]. Developers usually need C++. For traders and researchers, Python with NumPy is normally accepted. Ask.

## How to work through a problem

:::walk
1. **Repeat the problem** with a tiny example, and write down the expected result.
2. **Ask about the limits.** How large? Can values repeat? Negative? Is the order book sorted?
3. **Say the simple solution** and its cost. "Try all pairs, $n^2$."
4. **Improve it.** What is calculated again and again? Store it.
5. **Write it, and run your tiny example by hand** before they ask.
6. **Say what could break:** empty input, one element, rounding.
:::

## 1. Simulate first

A simulation is a fast check for any probability answer. In NumPy, avoid Python loops over trials.

```python game_sim.py
import numpy as np
# Roll until the total is at least 20. What is the average final total?
rng = np.random.default_rng(233); n = 400_000
rolls = rng.integers(1, 7, (n, 20)).cumsum(1)               # 20 rolls are always enough
first = (rolls >= 20).argmax(1); final = rolls[np.arange(n), first]
print(f"simulated {final.mean():.3f} +/- {1.96 * final.std() / n**.5:.3f}")
```

Always report the error with it. It shows that you know what a simulation is.

## 2. Then exactly: dynamic programming

Define the state, and write its value in terms of the next states.

```python game_dp.py
from functools import lru_cache
from fractions import Fraction as F

@lru_cache(None)
def final_total(s):                    # average final total, if the total is s now
    return F(s) if s >= 20 else sum(final_total(s + k) for k in range(1, 7)) / 6
print("exact average final total:", round(float(final_total(0)), 4))

@lru_cache(None)
def cards(r, b):                       # r red (+1) and b black (-1) are left. Stop at any time. Best average gain from here
    if r == 0: return F(0)
    if b == 0: return F(r)
    return max(F(0), F(r, r + b) * (1 + cards(r - 1, b)) + F(b, r + b) * (-1 + cards(r, b - 1)))
print("red and black card game, 26 of each:", round(float(cards(26, 26)), 4))

@lru_cache(None)
def pig(s):                            # each roll adds to s, but a 1 loses everything. Stop at any time
    return F(s) if s >= 40 else max(F(s), sum(pig(s + k) for k in range(2, 7)) / 6)
print("press-your-luck die: stop at", min(s for s in range(40) if pig(s) == s and s > 0), " value", round(float(pig(0)), 3))
```

The pattern is always the same: a function of the state, a stopping case, and "the better of stop and go on". The number of states decides the speed: 27 × 27 for the cards.

## 3. One number at a time

Prices arrive as a stream, and you cannot store them all. Update the mean and the variance with each new value (**Welford's method**).

```python running.py
import numpy as np
class Running:
    def __init__(s): s.n = 0; s.mean = 0.0; s.m2 = 0.0
    def add(s, x):
        s.n += 1; d = x - s.mean; s.mean += d / s.n; s.m2 += d * (x - s.mean)
    def var(s): return s.m2 / (s.n - 1)
x = 1e9 + np.random.default_rng(239).normal(0, 1, 100_000)       # large values with a small spread
r = Running()
for v in x: r.add(v)
naive = (np.sum(x * x) - np.sum(x)**2 / len(x)) / (len(x) - 1)
print(f"true {x.var(ddof=1):.4f}   running {r.var():.4f}   from sums of squares {naive:.4f}")
```

The formula "average of squares minus square of the average" fails here: it subtracts two huge, almost equal numbers. That remark alone earns points.

## 4. The largest value in a moving window

Highest price of the last $k$ minutes, for each minute. The simple way costs $n \times k$. A queue that keeps only values that can still matter costs $n$.

```python window_max.py
from collections import deque
def window_max(a, k):
    q, out = deque(), []                         # positions, with values from high to low
    for i, x in enumerate(a):
        while q and a[q[-1]] <= x: q.pop()       # a smaller, older value can never win again
        q.append(i)
        if q[0] <= i - k: q.popleft()            # too old
        if i >= k - 1: out.append(a[q[0]])
    return out
print(window_max([5, 3, 4, 8, 1, 2, 7, 6], 3))
```

## 5. Best trade with one buy and one sell

```python best_trade.py
def best_one(p):                                 # keep the lowest price so far
    low, best = p[0], 0
    for x in p: low = min(low, x); best = max(best, x - low)
    return best
def best_k(p, k, fee=0):                         # at most k trades, with a fee for each
    cash, hold = [0] * (k + 1), [float("-inf")] * (k + 1)
    for x in p:
        for j in range(1, k + 1):
            hold[j] = max(hold[j], cash[j - 1] - x)
            cash[j] = max(cash[j], hold[j] + x - fee)
    return cash[k]
p = [7, 1, 5, 3, 6, 4, 9, 2, 8]
print("one trade:", best_one(p), "  two trades:", best_k(p, 2), "  many trades with a fee of 2:", best_k(p, 5, 2))
```

## 6. An order book

Two heaps: the highest bid and the lowest ask on top. Orders at the same price are filled in order of arrival.

```python order_book.py
import heapq
class Book:
    def __init__(s): s.bids, s.asks, s.t = [], [], 0
    def order(s, side, price, size):
        mine, other, sign = (s.bids, s.asks, 1) if side == "buy" else (s.asks, s.bids, -1); fills = []; s.t += 1
        while size and other and sign * price >= sign * abs(other[0][0]):       # prices cross: trade
            p, t, q = other[0]; n = min(q, size); fills.append((abs(p), n)); size -= n
            if n == q: heapq.heappop(other)
            else: other[0] = (p, t, q - n)                                       # same place in the queue
        if size: heapq.heappush(mine, (-price if side == "buy" else price, s.t, size))
        return fills
b = Book()
for o in [("sell", 101, 5), ("sell", 100, 3), ("sell", 100, 4), ("buy", 98, 6)]: b.order(*o)
print("buy 9 at up to 101 ->", b.order("buy", 101, 9))
print("sell 8 at 97 or more ->", b.order("sell", 97, 8))
print("best bid", b.bids[0] if b.bids else None, "  best ask", b.asks[0])
```

Follow-ups: how do you cancel an order quickly (a dictionary from the order number, and mark it as dead), and what if prices have few steps (an array with one queue for each price is faster than a heap)?

## 7. Regression without storing the data

Regression needs only sums. So it can run over billions of rows, or on a moving window.

```python stream_ols.py
import numpy as np
rng = np.random.default_rng(241); n = 200_000
X = np.c_[np.ones(n), rng.normal(size=(n, 3))]; y = X @ [1, 2, 0, -1] + rng.normal(size=n)
A, b = np.zeros((4, 4)), np.zeros(4)
for i in range(0, n, 10_000):                                    # one block at a time
    x, t = X[i:i + 10_000], y[i:i + 10_000]; A += x.T @ x; b += x.T @ t
print("in blocks", np.linalg.solve(A, b).round(3), "  all at once", np.linalg.lstsq(X, y, rcond=None)[0].round(3))
```

To move the window, subtract the block that leaves. Candidates report a question about an efficient linear regression in Two Sigma's online test [[2]].

## 8. Fair randomness

```python fair.py
import random
from collections import Counter
random.seed(5)
def shuffle(a):                                  # Fisher-Yates: every order is equally likely
    for i in range(len(a) - 1, 0, -1):
        j = random.randint(0, i); a[i], a[j] = a[j], a[i]
    return a
def bad(a):                                      # swaps with ANY position: looks fine, but is not
    for i in range(len(a)):
        j = random.randint(0, len(a) - 1); a[i], a[j] = a[j], a[i]
    return a
for f in (shuffle, bad):
    c = Counter("".join(f(list("abc"))) for _ in range(60_000)); print(f.__name__.ljust(8), dict(sorted(c.items())))
def die7():                                      # a fair 1 to 7 from a fair 1 to 5
    while True:
        x = 5 * (random.randint(1, 5) - 1) + random.randint(1, 5)
        if x <= 21: return (x - 1) % 7 + 1
c = Counter(die7() for _ in range(70_000)); print("die7    ", [c[k] for k in range(1, 8)])
```

Why is the second shuffle wrong? It has $3^3 = 27$ equally likely paths for 6 orders, and 27 cannot be divided by 6.

## NumPy habits that interviewers notice

```text Slow                                        Better
for each day: loop over all stocks          (weights * returns).sum(1)
np.append in a loop                         create the full array first
apply(lambda row: ...) in pandas            work on whole columns
inv(A) @ b                                  solve(A, b)
x == 0.1 for decimals                       abs(x - 0.1) < 1e-9
signal * returns on the same row            signal.shift(1) * returns
```

The last line is not about speed. It is the look-ahead mistake from [Signals](#alpha-research), and interviewers plant it on purpose.

## What else to practise

These come up as in any software interview: hash maps, two pointers, binary search, sorting with intervals, graphs, and dynamic programming on strings and grids. Two problems a day with a 30-minute clock for three weeks is a reasonable dose. For developer roles, add C++ (memory, references, `std::vector` from scratch), threads and networks.

## Traps

- **Starting to type at once.** Two minutes of questions save ten.
- **Handing over a simulation as the final answer** when an exact one is easy.
- **Forgetting that dividing whole numbers and decimals differ.** `Fraction` is slow but exact, and good for checking.
- **Silence while you debug.** Say what you expected and what you see.

## Practice

:::qa [Quant coding|1] How would you check, in five lines, the claim that two random points on a stick form a triangle with chance 1/4?
Draw two uniform arrays, sort each pair, compute the three lengths, and take the average of "largest is below one half". With a million draws the error is about $\sqrt{0.19/10^6} = 0.0004$.
:::

:::qa [Quant coding|2] What is the median of a stream, updated after each number?
Two heaps: the lower half in a max-heap and the upper half in a min-heap, kept at equal size or with one more in the lower half. Each update costs $\log n$. The median is at the top. For a moving window use a sorted list, or accept an approximation.
:::

:::qa [Quant coding|2] You must count the paths of a 100-step random walk that stay above −5 and end at +10. How?
Dynamic programming on (step, position): the number of ways to be at $x$ is the sum of the ways at $x - 1$ and $x + 1$ one step earlier, with zero at −5 and below. That is $100 \times 200$ additions. There is also a formula from the mirror trick: all paths minus the mirrored ones that touch −5.
:::

:::qa [Quant coding|2] Compute $F_{10^{18}}$, a Fibonacci number, modulo $10^9 + 7$.
Write one step as a 2 by 2 matrix, and raise it to the power by repeated squaring: about 60 squarings. The same idea gives the state of a Markov chain after a huge number of steps.
:::

:::qa [Quant coding|3] An array of currency exchange rates: `rate[i][j]` is how much of $j$ you get for one unit of $i$. Is there a free profit?
You want a cycle whose product is above 1. Take $-\ln(\text{rate})$ as the length of each edge. The product is above 1 exactly when the total length is negative. So look for a negative cycle with Bellman-Ford, in $n^3$ steps.
:::

:::keys Key takeaways
- Simulate, then solve exactly, then make it fast.
- Dynamic programming: state, stopping case, better of stop and go on.
- Update statistics one value at a time, and avoid subtracting huge numbers.
- Shift the signal before you multiply it with returns.
:::

## References

1. Glassdoor. [HRT quant researcher review](https://www.glassdoor.com/Interview/Hudson-River-Trading-Interview-E470937-RVW99471833.htm). One candidate reports a coding test, two rounds of coding with statistics and probability, and a mixed final round.
2. Aced. [Quant researcher interview guide](https://www.aced.io/blog/quant-researcher-interview-guide). Coding questions reported for Citadel and Two Sigma.
