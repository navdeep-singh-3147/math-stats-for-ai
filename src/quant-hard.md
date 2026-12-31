eb: Trading firms · 11 of 12
title: Forty hard problems, solved
lead: Problems in the style of trading interviews, grouped by the idea that opens them. Try each for five minutes with a rough answer first. Every numerical answer here was checked by a program.
meta: 40 problems | Runnable: check.py
---
## How to use this page

Do five a day, aloud, with a clock. Before you calculate, say a rough answer. After you open the solution, write one line: *what should have told me to use this idea?* That line is what you keep.

If you want easier ones first, do [Classic puzzles](#puzzles).

:::flow What to try, when you do not know where to start. Click a box.
n a b 15 90 135 60 | Count things | an average? | Indicators: ask for the chance of each small thing, and add.
n b b 180 90 135 60 | Symmetry | who is special? | If nobody is special, the chances are equal.
n c a 345 90 135 60 | First step | a process? | Write the value now in terms of the value after one step.
n d a 510 90 135 60 | Fair game | walk, stopping? | Find something whose average does not change.
n e t 675 90 135 60 | Draw it | continuous? | Turn the question into an area.
e a b
e b c
e c d
e d e
:::

## Group 1: indicators and symmetry

:::qa [Hard problems|1] 1. A deck is shuffled. How many pairs of neighbouring cards are both red, on average?
There are 51 neighbouring pairs. Each is red-red with chance $\frac{26}{52} \times \frac{25}{51}$. So $51 \times \frac12 \times \frac{25}{51} = 12.5$.
:::

:::qa [Hard problems|1] 2. How many runs of one colour are there in a shuffled deck, on average? (RRBBBR has 3 runs.)
One for the first card, plus one each time the colour changes. A change happens with chance $26/51$ at each of 51 places: $1 + 26 = 27$.
:::

:::qa [Hard problems|1] 3. You turn over cards until you have seen all four aces. How many cards, on average?
The four aces cut the other 48 cards into 5 groups of equal average size, $48/5 = 9.6$. The last ace comes after four groups and four aces: $4 \times 9.6 + 4 = 42.4$.
:::

:::qa [Hard problems|2] 4. A bag has 3 red and 2 blue balls. You draw until only one colour is left. How many balls are left, on average? What colour are they, most likely?
A red ball is left at the end if it comes after both blue ones: chance $1/3$ for each, so 1 red on average. A blue one must come after all three red: $1/4$ each, so 0.5. In total 1.5. The last ball of the full order is red with chance $3/5$, so the rest are red with chance 60%.
:::

:::qa [Hard problems|2] 5. I roll three dice one after another. What is the chance that each is larger than the one before?
Choose 3 different faces: $\binom63 = 20$ ways, and only one order works. $20/216 = 5/54 = 9.3\%$.
:::

:::qa [Hard problems|2] 6. Six letters are put into six envelopes at random. What is the chance that exactly one is right?
Choose the right one (6 ways), and the other five must all be wrong (44 ways): $264/720 = 36.7\%$. It is almost the same as the chance of none right, 36.8%.
:::

:::qa [Hard problems|2] 7. You keep rolling a die and adding up. How many rolls until the total is divisible by 6, on average?
6. Whatever the total is now, exactly one of the six faces makes it divisible. So each roll succeeds with chance $1/6$, independent of the past.
:::

:::qa [Hard problems|2] 8. Eight people sit at a round table. What is the chance that two particular people are not neighbours?
Fix the first. The second has 7 free seats, of which 2 are next to the first. $5/7$.
:::

:::qa [Hard problems|3] 9. Three independent standard normals $X, Y, Z$. Given that $X$ is positive, what is the chance that it is the largest?
$P(X \text{ largest}) = 1/3$. $X$ is largest and negative only if all three are negative and $X$ is the largest of them: $\frac18 \times \frac13 = \frac1{24}$. So $\frac{1/3 - 1/24}{1/2} = \frac{7}{12}$.
:::

## Group 2: Bayes

:::qa [Hard problems|1] 10. One of 1,000 coins has two heads. You pick one at random and flip 10 heads in a row. What is the chance that the next flip is heads?
Odds for the special coin: $1 \times 1024$ to $999$, so 50.6%. Next heads: $0.506 + 0.494 \times 0.5 = 75.3\%$.
:::

:::qa [Hard problems|2] 11. An urn has 100 balls. The number of red ones is equally likely to be 0, 1, ..., 100. You draw a red ball and keep it. What is the chance that the next is red?
$2/3$. If the share $p$ of red balls were any number from 0 to 1, equally likely, then $P(\text{red}) = E[p] = \frac12$ and $P(\text{both red}) = E[p^2] = \frac13$, so the answer would be $\frac13 \div \frac12 = \frac23$. With 100 balls it is exactly the same: $E[R] = 50$ gives $P(\text{red}) = \frac12$, and $E[R(R-1)]/(100 \times 99) = \frac13$. The first red ball has raised your estimate from one half to two thirds.
:::

:::qa [Hard problems|2] 12. A coin has an unknown bias, uniform from 0 to 1. You see 3 heads in 4 flips. Fair price of a ₹1 bet on heads?
Beta(4, 2), with average $4/6$: ₹0.67. The rule is (heads + 1) / (flips + 2).
:::

:::qa [Hard problems|2] 13. I roll two dice and tell you truthfully: "at least one is a six". What is the chance that the sum is 10 or more?
11 outcomes have a six. With a six and the other 4, 5 or 6: (6,4), (4,6), (6,5), (5,6), (6,6) make 5. So $5/11$. If I had looked only at the first die and said "it is a six", the answer would be $3/6$. How I learned it matters.
:::

:::qa [Hard problems|3] 14. A test finds a bug with chance 1/2, if there is one. Before testing, you think there is a bug with chance 80%. How many clean tests until you are 95% sure that there is none?
Odds of a bug are 4 to 1. Each clean test halves them. You need odds below 1 to 19: $4 \times 2^{-n} \le \frac1{19}$, so $2^n \ge 76$ and $n = 7$.
:::

## Group 3: areas

:::qa [Hard problems|1] 15. Two people come to a café at random times between 12 and 1, and each waits 15 minutes. What is the chance that they meet?
Draw a square with their arrival times. They miss each other in two corner triangles with side $3/4$: together $9/16$. They meet with chance $7/16 = 44\%$.
:::

:::qa [Hard problems|2] 16. $X, Y, Z$ are uniform from 0 to 1. What is the chance that $X + Y < Z$?
For a fixed $Z = z$, the region $x + y < z$ is a triangle with area $z^2/2$. Average: $\int_0^1 \frac{z^2}{2}dz = \frac16$.
:::

:::qa [Hard problems|2] 17. A point is chosen at random in a square with side 1. How far is it from the nearest side, on average?
It is further than $t$ from every side with chance $(1 - 2t)^2$. Add this up from 0 to $1/2$: $\int_0^{1/2}(1-2t)^2dt = \frac16$.
:::

:::qa [Hard problems|2] 18. Two uniform numbers from 0 to 1. What is the average of the smaller divided by the larger?
$1/2$. Given the larger one, the smaller is uniform between 0 and it. So the ratio is uniform from 0 to 1.
:::

:::qa [Hard problems|3] 19. $X$ and $Y$ are independent standard normals. What is $P(X > 2Y \mid Y > 0)$?
The pair points in a uniformly random direction. $Y > 0$ is half of the circle. $X > 2Y$ with $Y > 0$ is the angle between the $x$-axis and the line $y = x/2$: $\arctan(1/2) = 26.6°$. So $26.6/180 = 14.8\%$.
:::

:::qa [Hard problems|3] 20. You cut a stick at a random point, and then cut the longer piece at a random point. What is the chance that the three pieces make a triangle?
Let the longer piece be $\ell$, uniform from $1/2$ to 1. The second cut must leave no piece longer than $1/2$, so it must lie between $\ell - \frac12$ and $\frac12$: length $1 - \ell$, out of $\ell$. Average of $\frac{1-\ell}{\ell}$ for $\ell$ uniform on $[\frac12, 1]$: $2\ln 2 - 1 = 38.6\%$.
:::

## Group 4: walks and fair games

:::qa [Hard problems|1] 21. A fair walk starts at 0. What is the chance of reaching +3 before −7, and how many steps does it take on average?
$7/10$, and $3 \times 7 = 21$ steps.
:::

:::qa [Hard problems|2] 22. A frog sits on a corner of a triangle and jumps to one of the other two at random. What is the chance that it is back at the start after 4 jumps?
$p_{n+1} = \frac{1 - p_n}{2}$, with $p_0 = 1$: 0, 1/2, 1/4, 3/8. So $3/8$. In general $\frac13 + \frac23\left(-\frac12\right)^n$.
:::

:::qa [Hard problems|2] 23. In an election, A gets 60 votes and B gets 40. They are counted in random order. What is the chance that A leads all the way through?
$\frac{60 - 40}{100} = 20\%$. This is the ballot theorem, and it follows from the mirror trick. Check a small case: 2 against 1 gives $1/3$: only AAB works, out of 3 orders.
:::

:::qa [Hard problems|2] 24. A walk goes up with chance 0.4 and down with 0.6. What is the chance that it is ever at +1?
Let it be $r$. $r = 0.4 + 0.6r^2$, because after a step down it must climb twice. The solutions are 1 and $2/3$, and the smaller one is right: $2/3 = p/q$.
:::

:::qa [Hard problems|3] 25. You flip a fair coin until heads and tails are equally often. Will it happen? How long does it take?
It happens with certainty, but the average waiting time is infinite. The chance that it takes more than $2n$ flips falls only like $1/\sqrt{\pi n}$: still 5.6% after 200 flips. A bet that "always comes back" can cost you everything before it does.
:::

:::qa [Hard problems|3] 26. Every bacterium splits into two with chance 0.6 and dies with chance 0.4 each hour. You start with one. What is the chance that the colony never dies out? With three?
Dying out: $d = 0.4 + 0.6d^2$, so $d = 2/3$. One survives with $1/3$. All three families must die out: $(2/3)^3 = 8/27$, so three survive with $19/27 = 70\%$.
:::

## Group 5: when to stop

:::qa [Hard problems|1] 27. You see up to three uniform numbers from 0 to 1, one at a time. You keep one, and cannot go back. What is the best plan?
Work backwards. With one left: 0.5. With two left: accept if it is above 0.5, worth $\frac{1 + 0.5^2}{2} = 0.625$. With three left: accept if above 0.625, worth $\frac{1 + 0.625^2}{2} = 0.695$.
:::

:::qa [Hard problems|2] 28. You roll a die again and again and collect the total in rupees. If a 1 appears, you lose everything. When do you stop?
With $S$ collected, one more roll adds $\frac{2+3+4+5+6}{6} = \frac{20}{6}$ on average and loses $\frac S6$. So continue while $S < 20$, and stop at 20.
:::

:::qa [Hard problems|2] 29. I flip until the first head. If it takes $n$ flips you get ₹$2^n$, but I own only ₹1,024. What is a fair price?
For $n = 1$ to 10, each adds $2^{-n} \times 2^n = 1$: ₹10. After that you get 1,024 with chance $1/1024$: ₹1. In total ₹11. Without the limit the average is infinite, and it all comes from money that nobody has.
:::

:::qa [Hard problems|3] 30. 26 red and 26 black cards are turned over one by one. Before each, you may bet any part of your money at even odds on its colour. You start with ₹1. How much can you be sure to have at the end?
₹9.08, for certain. Bet the share $\frac{|r - b|}{r + b}$ on the colour with more cards left. To see why, split your rupee equally over all $\binom{52}{26}$ possible orders, and let each part bet everything on its own order. Exactly one part wins every time, and grows to $2^{52}/\binom{52}{26} = 9.08$. The random order changes nothing.
:::

:::qa [Hard problems|3] 31. You roll two dice as often as you like and add up all totals, but a total of 7 loses everything. When do you stop?
A roll that is not 7 adds $7 - 7 \times \frac16 = \frac{35}{6}$ on average, and a 7 costs $\frac S6$. Continue while $S < 35$.
:::

## Group 6: statistics in one line

:::qa [Hard problems|1] 32. Two unbiased measurements of the same quantity have variances 1 and 4. What is the best way to combine them?
Weight by one over the variance: 0.8 and 0.2. The variance is $\frac{1}{1 + 1/4} = 0.8$, better than either one.
:::

:::qa [Hard problems|1] 33. $X$ and $Y$ are independent with equal variance. What is the correlation of $X$ and $X + Y$?
$\frac{\sigma^2}{\sigma \cdot \sigma\sqrt2} = 0.707$.
:::

:::qa [Hard problems|2] 34. Two signals each have a correlation of 0.10 with the return, and 0.5 with each other. What is the best combined correlation?
Average them: $\frac{0.10 + 0.10}{\sqrt{2 + 2 \times 0.5}} = \frac{0.2}{1.732} = 0.115$. If they were unrelated, it would be 0.141.
:::

:::qa [Hard problems|2] 35. You roll a die, and then roll that many dice. What are the mean and the variance of the total of the second throw?
Mean: $3.5 \times 3.5 = 12.25$. Variance: $E[N]\sigma^2 + \mathrm{Var}(N)\mu^2 = 3.5 \times \frac{35}{12} + \frac{35}{12} \times 12.25 = 45.9$. Most of it comes from how many dice you throw.
:::

:::qa [Hard problems|3] 36. $n$ people each pick a uniform number from 0 to 1. You know the highest was 0.9. Best estimate of $n$?
Likelihood: $n \times 0.9^{n-1}$. The ratio of $n + 1$ to $n$ is $\frac{n+1}{n} \times 0.9$, which is above 1 while $n < 9$. So it is highest at $n = 9$ and $n = 10$, which are equally good. A check: the highest of $n$ averages $\frac{n}{n+1}$, which is 0.9 for $n = 9$.
:::

## Group 7: logic and counting

:::qa [Hard problems|1] 37. There are 25 horses and a track for 5. No clock. How many races do you need to find the fastest three?
7. Five races of five. Race the five winners. The overall winner is first. Only five others can still be second or third: the second and third from the winner's group, the second-placed winner and the second from that group, and the third-placed winner. Race those.
:::

:::qa [Hard problems|2] 38. You have 100 floors and two identical eggs. What is the smallest number of drops that always finds the highest safe floor?
14. If the first egg breaks at your first try from floor $n$, you need up to $n - 1$ more drops. To keep the total the same, go up one floor less each time: $n + (n-1) + \dots + 1 \ge 100$, so $n = 14$. Start at 14, then 27, 39, and so on.
:::

:::qa [Hard problems|2] 39. How many paths go from the bottom left to the top right of a 4 by 4 grid, moving only right or up, without crossing the diagonal?
All paths: $\binom84 = 70$. Those that cross are mirrored into paths that end one step off: $\binom83 = 56$. The rest: 14. These are the Catalan numbers: 1, 2, 5, 14, 42.
:::

:::qa [Hard problems|3] 40. 100 people wear hats, each red or blue, at random. They stand in a line, and each sees only the hats in front. From the back, each says one colour. How many can be saved for sure?
99. The person at the back says "red" if they see an odd number of red hats. Everyone else then knows whether the number was odd, hears all the answers behind, and sees all the hats in front, so they can work out their own. The first person is right half of the time.
:::

## Checking them by program

A sample of the simulations that were used to check this page.

```python check.py
import numpy as np
from math import comb, log
rng = np.random.default_rng(251); n = 400_000
deck = np.argsort(rng.random((60_000, 52)), 1) < 26
print("1. red neighbours      ", (deck[:, 1:] & deck[:, :-1]).sum(1).mean().round(2), " answer 12.5")
aces = np.argsort(rng.random((60_000, 52)), 1) < 4
print("3. cards until 4 aces  ", (52 - aces[:, ::-1].argmax(1)).mean().round(2), " answer 42.4")
z = rng.normal(size=(n, 3)); pos = z[:, 0] > 0
print("9. largest if positive ", (z.argmax(1) == 0)[pos].mean().round(3), " answer", round(7 / 12, 3))
red = rng.integers(0, 101, n); a = rng.random(n) < red / 100; b = rng.random(n) < (red - 1) / 99
print("11. second red         ", b[a].mean().round(3), " answer 0.667")
print("19. angle              ", (z[:, 0] > 2 * z[:, 1])[z[:, 1] > 0].mean().round(3), " answer 0.148")
c = rng.random(n); long = np.maximum(c, 1 - c); d = rng.random(n) * long
print("20. triangle           ", (np.maximum(d, long - d) < 0.5).mean().round(3), " answer", round(2 * log(2) - 1, 3))
money = np.ones(5)
for i, g in enumerate(rng.random((5, 52)).argsort(1) < 26):
    r = b_ = 26
    for x in g:
        bet = (r - b_) / (r + b_); money[i] *= 1 + bet if x else 1 - bet; r, b_ = r - x, b_ - (not x)
print("30. final money        ", money.round(3), " answer", round(2**52 / comb(52, 26), 3))
N = rng.integers(1, 7, n); tot = (rng.integers(1, 7, (n, 6)) * (np.arange(6) < N[:, None])).sum(1)
print("35. mean and variance  ", tot.mean().round(2), tot.var().round(1), " answer 12.25 and 45.9")
```

:::keys Key takeaways
- Rough answer first. It catches most mistakes.
- For averages: indicators. For chances with no special person: symmetry.
- For processes: one step, or something whose average never changes.
- Afterwards, write down which hint should have told you.
:::
