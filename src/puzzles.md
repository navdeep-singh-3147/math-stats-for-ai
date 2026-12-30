eb: Probability · 8 of 8
title: Classic puzzles, solved
lead: Twenty puzzles that keep coming back, grouped by the idea that cracks them. Learn the idea, not the answer. Interviewers change the numbers and the story, and the method survives.
meta: Runnable: check_puzzles.py | 20 puzzles
---
## How to use this page

Read a puzzle, close the answer, and give yourself five minutes with a pen. If you are stuck, read only the group heading, which names the tool. After solving one, change a number and solve it again.

:::flow Which tool cracks it? Decide from the shape of the question.
n q bx 20 100 120 60 | The puzzle | what is asked? | Read the question twice and restate it.
n a b 190 10 230 50 | A count of things | indicators + linearity | Expected number of matches, pairs, runs, records.
n b t 190 72 230 50 | Time until something | states + one-step equations | Waiting for patterns, walks, collecting.
n c a 190 134 230 50 | A chance after a clue | Bayes with odds | Coins from bags, cards, doors.
n d r 190 196 230 50 | A best strategy | work backwards | Optional re-rolls, stopping, choosing.
n e g 470 10 260 50 | 1, 2, 3, 4, 5 below | | Group 1
n f g 470 72 260 50 | 6, 7, 8, 9, 10 below | | Group 2
n g g 470 134 260 50 | 11, 12, 13, 14 below | | Group 3
n h g 470 196 260 50 | 15 to 20 below | | Group 4
e q a
e q b
e q c
e q d
e a e
e b f
e c g
e d h
:::

## Group 1: indicators and symmetry

:::qa [Puzzles|1] 1. A deck of 52 cards is shuffled. How many cards do you expect before the first ace?
9.6. The 4 aces cut the other 48 cards into 5 gaps, all equal on average by symmetry: $48/5 = 9.6$. The first ace is at position 10.6 on average. The same argument gives the expected position of any special item.
:::

:::qa [Puzzles|2] 2. 50 pairs of socks are in a drawer. You pull out 10 socks at random. How many matching pairs do you expect?
Use one indicator per pair. $P(\text{both socks of a pair drawn}) = \frac{10}{100}\times\frac{9}{99} = \frac{1}{110}$. Expected pairs: $50/110 = 0.45$.
:::

:::qa [Puzzles|2] 3. 20 people sit at random around a round table, 10 couples. How many couples sit together, on average?
There are 19 other seats and 2 of them are next to you, so each couple is together with probability $2/19$. Expected: $10 \times 2/19 = 1.05$.
:::

:::qa [Puzzles|2] 4. 100 noodles are in a bowl. You repeatedly pick two free ends at random and tie them, until no ends are left. How many loops do you expect?
With $k$ noodles (counting tied chains as one) there are $2k$ ends. After picking one end, $2k-1$ remain and one of them closes a loop, so the chance is $1/(2k-1)$. The total is $\sum_{k=1}^{100} \frac{1}{2k-1} = 3.28$. It grows only like $\frac12 \ln n$.
:::

:::qa [Puzzles|3] 5. $n$ points are placed at random on a circle. What is the chance they all lie in some half circle?
$n/2^{n-1}$. Give each point the event "all others lie within the half circle clockwise from me". Each has probability $1/2^{n-1}$, and at most one can happen at a time, so the probabilities add. For 3 points it is 3/4; for 4 it is 1/2. This turns "or" into a sum because the events exclude each other.
:::

## Group 2: states and one-step equations

:::qa [Puzzles|1] 6. How many flips until you see three heads in a row?
14. Let $E_k$ be the expected flips to get $k$ heads in a row. After reaching $k-1$ in a row you flip once more; half the time you finish, half the time you start over: $E_k = E_{k-1} + 1 + \frac12 E_k$, so $E_k = 2E_{k-1} + 2$. That gives 2, 6, 14, 30, or $2^{k+1} - 2$.
:::

:::qa [Puzzles|2] 7. You flip until HHT or HTT appears. Which is more likely to come first?
HHT, with probability 2/3. Nothing matters until the first H. Then: a second H makes HHT certain (tails must come eventually before any HTT). If instead the next is T: another T gives HTT, an H puts you back at "one H". So $p = \frac12 + \frac12 \cdot \frac12\, p$, and $p = 2/3$.
:::

:::qa [Puzzles|2] 8. Bobo the amoeba either dies, stays as one, splits in two or splits in three, each with probability 1/4, every minute. All descendants act the same way. What is the chance the family dies out?
Let $x$ be the extinction chance. $x = \frac14(1 + x + x^2 + x^3)$, so $x^3 + x^2 - 3x + 1 = 0$, which factors as $(x-1)(x^2 + 2x - 1) = 0$. The root below 1 is $x = \sqrt2 - 1 \approx 0.414$. The smaller root is correct because the mean number of offspring, 1.5, is above 1.
:::

:::qa [Puzzles|2] 9. A miner is trapped with three doors. One leads out in 2 hours. The others return him after 3 and 5 hours. He picks at random each time, with no memory. How long until he is out?
$E = \frac13(2) + \frac13(3 + E) + \frac13(5 + E)$, so $E = 10$ hours. If he remembered which doors failed, the answer is smaller: $\frac13(2) + \frac13(3 + \frac12 \cdot 2 + \frac12(5+2)) + \frac13(5 + \frac12\cdot2 + \frac12(3+2)) = 6$ hours.
:::

:::qa [Puzzles|3] 10. You roll a die until a 6 comes up. Given that every roll was even, how many rolls do you expect?
1.5, not 3. The tempting answer imagines a die with only 2, 4 and 6. But conditioning on "no odd number appeared" favours short sequences. The chance of finishing at roll $n$ with all even is $(\frac26)^{n-1}\frac16$, which is a geometric with stopping probability $1 - \frac13 = \frac23$. Its mean is 3/2.
:::

## Group 3: Bayes and careful wording

:::qa [Puzzles|1] 11. A bag has a fair coin, a two-headed coin and a two-tailed coin. You draw one, flip it, and see heads. What is the chance the other side is also heads?
2/3. There are three heads faces: one on the fair coin and two on the two-headed coin. All are equally likely to be showing, and two have heads behind them.
:::

:::qa [Puzzles|2] 12. In a country every family has children until the first girl, then stops. What is the share of girls?
Half. Every birth is a fair coin, whatever the stopping rule, so the total number of boys equals the number of girls on average. Each family has 1 girl and $\sum_{k\ge0} k/2^{k+1} = 1$ boy on average. No stopping rule can change the share of a fair process, for the same reason that betting systems fail.
:::

:::qa [Puzzles|2] 13. Two envelopes hold money, one twice as much as the other. You open one and find ₹100. The other has ₹50 or ₹200, so on average ₹125. Should you always switch?
No. The argument assumes that ₹50 and ₹200 are equally likely *given* that you saw ₹100, for every possible amount. No proper probability distribution of amounts allows that. With a real prior, large amounts are more likely to be the larger envelope. Without a prior, by symmetry switching gains nothing on average.
:::

:::qa [Puzzles|3] 14. 100 prisoners' numbers are placed in 100 boxes at random. Each prisoner may open 50 boxes. If everyone finds their own number, all go free. No communication after the start. What is the best strategy and its success rate?
About 31%. Each starts at the box with their own number, then goes to the box named by the slip inside, and so on. They succeed exactly when the permutation has no cycle longer than 50. The chance of a cycle of length $k > 50$ is $1/k$, so success is $1 - \sum_{k=51}^{100} \frac1k = 0.312$. Opening at random gives $2^{-100}$. The strategy makes everyone's successes happen together.
:::

## Group 4: strategies, worked backwards

:::qa [Puzzles|1] 15. You roll a die up to three times and may stop at any point, keeping the last value. What is the game worth?
4.67. Work backwards. One roll left is worth 3.5. With two left, keep 4 or more: $\frac12(5) + \frac12(3.5) = 4.25$. With three left, keep 5 or more: $\frac13(5.5) + \frac23(4.25) = 4.67$.
:::

:::qa [Puzzles|2] 16. You draw cards one at a time from 26 red and 26 black. A red pays +1, a black costs 1. You may stop whenever you like. Is the game worth playing?
Yes, about 2.62. You can never lose, because the total over all 52 cards is 0, so playing to the end returns 0 at worst. With $r$ red and $b$ black left, the value is $V(r,b) = \max\big(b - r,\ \frac{r}{r+b}[V(r{-}1,b)] + \frac{b}{r+b}[V(r,b{-}1)]\big)$, where $b - r$ is your current score if you stop. Compute it with dynamic programming, as the code below does.
:::

:::qa [Puzzles|2] 17. You interview 100 candidates one at a time and must accept or reject on the spot. How do you maximise the chance of getting the best?
Reject the first $100/e \approx 37$, then take the first one better than all of those. You succeed about 37% of the time. The reasoning: with cut-off $r$, success needs the best to be at some position $i > r$ and the best of the first $i-1$ to be among the first $r$, so $P = \frac{r}{n}\sum_{i=r+1}^{n}\frac{1}{i-1} \approx x\ln(1/x)$, largest at $x = 1/e$.
:::

:::qa [Puzzles|2] 18. You and an opponent each get a private uniform number on 0 to 1. You may each redraw once, without seeing the other's choice. Higher number wins. What is your strategy?
Redraw below a cut-off $c$. In equilibrium, a player holding exactly $c$ is indifferent. The final value is below $c$ with probability $c^2$, so keeping $c$ wins with chance $c^2$. Redrawing gives you a fresh uniform number, which beats the opponent with chance $\int_0^1 F(x)\,dx$, where $F$ is the distribution of their final value. That equals $1 - E[\text{final}] = 1 - \frac{1 + c - c^2}{2}$. Setting $c^2 = \frac{1 - c + c^2}{2}$ gives $c^2 + c - 1 = 0$, so $c = 0.618$, the golden ratio.
:::

:::qa [Puzzles|3] 19. Three people are in a duel, in turn. A hits 1/3 of the time, B 1/2, C always. A shoots first, and each acts in their own interest. What should A do?
Miss on purpose. If A kills C, B then shoots at A with a 1/2 chance. If A kills B, C kills A for certain. If A misses, B shoots at C, the bigger threat. Half the time B hits, and A then faces B with the first shot: $\frac13 + \frac23\cdot\frac12 w = w$, so $w = 1/2$. Otherwise C kills B, and A has one shot at C: 1/3. Total: $\frac12\cdot\frac12 + \frac12\cdot\frac13 = 5/12 \approx 0.417$, better than either target.
:::

:::qa [Puzzles|3] 20. You have a biased coin with unknown $p$. How do you get a fair flip? How many flips does it take?
Flip twice. HT means heads, TH means tails, and otherwise repeat. HT and TH both have probability $p(1-p)$. The expected number of flips is $2/(2p(1-p)) = 1/(p(1-p))$, which is 4 for a fair coin and 11.1 for $p = 0.1$. This is von Neumann's trick, and it relies on the flips being independent.
:::

## Attacking a puzzle you have never seen

This is what to do with your first two minutes. Here is a full example, with the thinking written out.

**"You roll a die repeatedly and add up the numbers. What is the chance that the running total hits exactly 100 at some point?"**

:::walk
1. **Restate it.** Totals jump by 1 to 6. Some totals are skipped. Is 100 landed on or jumped over?
2. **Make it small.** What is the chance of hitting a total of 1? Only by rolling a 1 first: 1/6. A total of 2? Roll a 2, or a 1 and a 1: 1/6 + 1/36 = 7/36.
3. **Look for a recursion.** To hit $n$, you must have been at $n-1$, ..., $n-6$, and rolled the right number: $h(n) = \frac16[h(n-1) + \dots + h(n-6)]$.
4. **Think about large $n$.** The start no longer matters, so $h(n)$ settles to a constant. What constant?
5. **Use an average.** A roll moves you 3.5 steps on average. So in the long run you land on 1 in every 3.5 totals: 2/7 ≈ 28.6%.
6. **Check.** $h(6)$ is 36%, and $h(20)$ is about 28.6%. The guess holds.
:::

The steps that did the work were "make it small" and "think about large". They work on most puzzles.

### Five questions to ask when you are stuck

| Ask | Because |
|---|---|
| What if there were only 2 or 3 of them? | You can list everything and see the pattern |
| What if there were a million? | Details vanish and the main effect shows |
| What does not change? | A fixed quantity can answer the question by itself |
| Can I swap two things without changing the problem? | Then they have equal probability |
| What happens just before the end? | Last-step reasoning often gives an equation |

## Checking answers with code

If you can simulate it, you can check it. Practise describing the simulation in one sentence, because offering one is a strong way to finish an answer.

```python check_puzzles.py
import numpy as np
from functools import lru_cache
rng = np.random.default_rng(11)

print("1  cards before first ace   ", round(np.mean([np.argmax(rng.permutation(52) < 4) for _ in range(40000)]), 2))
print("4  noodle loops             ", round(sum(1 / (2 * k - 1) for k in range(1, 101)), 2))

pts = rng.random((200_000, 4)); pts.sort(axis=1)                 # points on a circle of length 1
gaps = np.diff(np.c_[pts, pts[:, 0] + 1], axis=1)
print("5  4 points in a half circle", round(np.mean(gaps.max(axis=1) >= 0.5), 3))

wins = 0
for _ in range(40000):
    s = ""
    while s[-3:] not in ("HHT", "HTT"): s += "HT"[rng.integers(2)]
    wins += s[-3:] == "HHT"
print("7  HHT before HTT           ", round(wins / 40000, 3))

kept = []
while len(kept) < 40000:
    n = 0
    while True:
        r = rng.integers(1, 7); n += 1
        if r % 2: break
        if r == 6: kept.append(n); break
print("10 rolls to a 6, all even   ", round(np.mean(kept), 2))
print("14 prisoners                ", round(1 - sum(1 / k for k in range(51, 101)), 3))

@lru_cache(None)
def V(r, b):
    if r == 0: return b          # only black left: stop now
    if b == 0: return 0                               # only red left: take them all, score ends at 0
    return max(b - r, r / (r + b) * V(r - 1, b) + b / (r + b) * V(r, b - 1))
print("16 red/black card game      ", round(V(26, 26), 3))

def duel():
    # A deliberately misses, B shoots C, then the two left alternate
    if rng.random() < .5:                             # B hits C, A shoots first against B
        while True:
            if rng.random() < 1/3: return 1
            if rng.random() < 1/2: return 0
    return rng.random() < 1/3                         # C kills B, A gets one shot at C
print("19 A survives by missing    ", round(np.mean([duel() for _ in range(100000)]), 3))
```

:::keys Key takeaways
- Name the shape of the question first: count, time, clue or strategy.
- Events that cannot happen together let you add probabilities.
- For the best strategy, solve the last decision first.
- Finish by describing how you would simulate it.
:::

## References

1. Blitzstein and Hwang. [Introduction to Probability](http://probabilitybook.net). The worked examples and exercises include several puzzles from this family, with full derivations.
2. Quantt. [Quant probability interview questions](https://www.quantt.co.uk/resources/quant-probability-interview-questions). Lists coin-pattern waiting times such as HTH (answer 10) among commonly asked questions.
