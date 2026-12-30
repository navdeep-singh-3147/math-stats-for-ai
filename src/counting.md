eb: Probability · 1 of 8
title: Counting and basic rules
lead: Most interview probability questions reduce to three rules and four ways of counting. The skill is noticing which one applies, and what "or", "at least" and "without replacement" do to it.
meta: Runnable: birthday.py
---
## The question behind this page

Your service assigns each upload a random ID with 32 bits, so there are about 4.3 billion possible IDs. A colleague says collisions are impossible at your scale of 100,000 uploads. Are they right?

They are not. The chance of at least one collision is about 69%. By the end of this page you can work that out on a whiteboard in one minute.

## Three rules that everything rests on

A **sample space** is the list of everything that could happen. An **event** is any subset of it. Probability assigns each event a number between 0 and 1, and obeys three rules.

1. **Complement.** $P(\text{not } A) = 1 - P(A)$. Use it whenever you see "at least one".
2. **Addition.** $P(A \text{ or } B) = P(A) + P(B) - P(A \text{ and } B)$. The subtraction removes outcomes you counted twice.
3. **Multiplication.** $P(A \text{ and } B) = P(A)\,P(B \mid A)$. If the events are independent, meaning that knowing one tells you nothing about the other, this becomes $P(A)\,P(B)$.

```text Example: the three rules on one server fleet
Two independent servers. Each is down 2% of the time.

Both down            0.02 x 0.02              = 0.0004   multiplication, independent
At least one down    0.02 + 0.02 - 0.0004     = 0.0396   addition
At least one down    1 - 0.98 x 0.98          = 0.0396   complement, same answer
Exactly one down     2 x 0.02 x 0.98          = 0.0392   two orders, added

Now suppose they share a power supply, and P(B down | A down) = 0.5.
Both down            0.02 x 0.5               = 0.01     25 times worse
```

The last line is the point interviewers look for. Multiplying probabilities is only allowed when events are independent, and in production they rarely are.

### Mutually exclusive is not independent

**Mutually exclusive** means the events cannot both happen: $P(A \text{ and } B) = 0$. **Independent** means $P(A \text{ and } B) = P(A)P(B)$. If both have positive probability they cannot be both: when $A$ happens and rules out $B$, it has told you a great deal about $B$.

## Four ways of counting

When all outcomes are equally likely, probability is a ratio of counts: favourable outcomes over all outcomes. Two questions decide the formula. Does order matter? Can an item repeat?

| | Order matters | Order does not matter |
|---|---|---|
| **Repeats allowed** | $n^k$: PIN codes | $\binom{n+k-1}{k}$: scoops of ice cream |
| **No repeats** | $\frac{n!}{(n-k)!}$: podium places | $\binom{n}{k} = \frac{n!}{k!(n-k)!}$: committees |

:::flow Two questions pick the counting formula.
n s bx 20 90 130 56 | Pick k from n | does order matter? | Ask first: is (Asha, Ravi) different from (Ravi, Asha)?
n o b 230 30 150 56 | Order matters | repeats allowed? | Codes, rankings, schedules, sequences of cards.
n u t 230 160 150 56 | Order ignored | repeats allowed? | Teams, hands of cards, subsets.
n a b 470 5 240 44 | n^k | | Yes: 4-digit PINs, 10^4 = 10,000.
n b b 470 60 240 44 | n! / (n−k)! | | No: gold, silver, bronze among 8 runners, 8·7·6 = 336.
n c t 470 140 240 44 | n! / (k!(n−k)!) | | No repeats: committees of 3 from 8, 336/3! = 56. Divide by k! because each group was counted once per ordering.
n d t 470 195 240 44 | C(n+k−1, k) | | Repeats allowed: 3 scoops from 8 flavours, C(10,3) = 120. This is the stars and bars count.
e s o yes
e s u no
e o a yes
e o b no
e u c no
e u d yes
:::

### Order: be consistent

You can solve most card problems either with ordered outcomes or unordered ones. The rule is to use the same choice in the numerator and the denominator.

```text Example: two aces from a 52-card deck
Ordered     (4 x 3) / (52 x 51)            = 12 / 2652   = 1/221
Unordered   C(4,2) / C(52,2)               = 6 / 1326    = 1/221
Wrong       C(4,2) / (52 x 51)             mixes the two and is off by a factor of 2
```

### Stars and bars

How many ways can 10 identical credits go to 4 users? Picture 10 stars in a row and 3 bars that cut them into 4 groups. There are 13 positions, and you choose 3 for the bars: $\binom{13}{3} = 286$. If every user must get at least one, give one to each first, then distribute the other 6: $\binom{9}{3} = 84$.

A warning: these 286 splits are **not equally likely** if credits are thrown at random. Counting them is fine, but dividing by 286 to get a probability is a classic error.

## "At least one" and the birthday problem

The birthday problem asks how many people you need before two of them probably share a birthday. The direct count is horrible. The complement is easy.

:::walk
1. **Flip the question.** $P(\text{some match}) = 1 - P(\text{all different})$.
2. **Seat people one at a time.** The second person avoids the first with probability 364/365, the third avoids both with 363/365, and so on.
3. **Multiply.** $P(\text{all different}) = \prod_{i=0}^{k-1}\left(1 - \frac{i}{365}\right)$.
4. **Approximate.** For small $x$, $1 - x \approx e^{-x}$, so the product is about $e^{-k(k-1)/2n}$ for $n$ days.
5. **Invert.** Setting this to 1/2 gives $k \approx 1.18\sqrt{n}$. For 365 days that is about 23.
:::

The reason it feels wrong is that you think about matches with *yourself*. With 23 people there are $\binom{23}{2} = 253$ pairs, and any of them can match.

Now the upload IDs from the top of the page, computed exactly and with the approximation.

```python birthday.py
import math

def collision(k, n):
    """Exact chance that k random items from n values contain a repeat."""
    log_all_different = sum(math.log1p(-i / n) for i in range(k))
    return 1 - math.exp(log_all_different)

approx = lambda k, n: 1 - math.exp(-k * (k - 1) / (2 * n))

print("23 people, 365 days      ", round(collision(23, 365), 4), " approx", round(approx(23, 365), 4))
print("100,000 IDs, 32 bits     ", round(collision(100_000, 2**32), 4), " approx", round(approx(100_000, 2**32), 4))
print("100,000 IDs, 64 bits     ", f"{approx(100_000, 2**64):.1e}")
print("IDs for a 50% chance, 32 bits:", round(1.1774 * math.sqrt(2**32)))
```

:::say Say it in the interview: hash collisions
"This is the birthday problem. What matters is the number of pairs, which grows with the square of the number of items, so collisions appear at around the square root of the space. For 32 bits that is about 77,000 items for a 50% chance. At 100,000 uploads we should expect a collision, so I would use 64 bits or more, or check for existence on insert."
:::

## Inclusion and exclusion

For three events, add the singles, subtract the pairs, add back the triple:

$$P(A \cup B \cup C) = P(A)+P(B)+P(C) - P(AB)-P(AC)-P(BC) + P(ABC)$$

The famous use is the **matching problem**. $n$ people drop their hats in a pile and each takes one at random. What is the chance that nobody gets their own? Inclusion-exclusion gives $1 - 1 + \frac{1}{2!} - \frac{1}{3!} + \dots$, which approaches $1/e \approx 0.368$. It is already 0.367 at $n = 5$, and it hardly depends on $n$ after that.

## Symmetry: the shortcut that saves minutes

If a problem treats positions alike, every position has the same probability.

```text Examples: answers with no calculation
What is the chance the LAST card in a shuffled deck is an ace?
  Every position is equally likely to hold any card.                    4/52 = 1/13

100 people draw 100 slips, 1 is the prize. Is it better to go first or last?
  The same. Each slip is equally likely to be the prize.                1/100

Five friends finish a race in random order. P(Asha beats Ravi)?
  Swap their names: nothing changes.                                    1/2

What is the chance Asha beats Ravi AND Ravi beats Meera?
  3! = 6 orders of the three are equally likely, one works.             1/6
```

The second example surprises people. The tenth person has a lower chance *if we already know the first nine lost*, but before anyone looks, all positions are equal.

## Worked by hand

### Why we divide by k!

Choose 2 people from Asha, Ravi and Meera. Write down every ordered choice first.

```text Listing the choices
Ordered:   Asha-Ravi   Ravi-Asha   Asha-Meera   Meera-Asha   Ravi-Meera   Meera-Ravi     6 choices
As teams:  {Asha, Ravi}            {Asha, Meera}             {Ravi, Meera}               3 teams

Each team appears 2 times, once for each order of its 2 people.
So teams = 6 / 2 = 3.   With groups of 3, each would appear 3 x 2 x 1 = 6 times, so divide by 6.
```

That is all $\binom nk$ is: count with order, then divide by the number of ways to order one group.

### A longer question, one step at a time

**A team of 5 is chosen from 7 engineers and 6 analysts. What is the chance that it has exactly 3 engineers?**

:::walk
1. **Does order matter?** No, a team is a group. Use $\binom nk$.
2. **Count all teams.** 13 people, choose 5: $\binom{13}{5} = 1287$.
3. **Count the good teams in two independent choices.** 3 engineers from 7: $\binom73 = 35$. Then 2 analysts from 6: $\binom62 = 15$.
4. **Multiply the choices.** Every engineer trio can go with every analyst pair: $35 \times 15 = 525$.
5. **Divide.** $525/1287 = 40.8\%$.
6. **Check.** The parts must sum to all 5 people (3 + 2) and to all groups (7 + 6 = 13). They do.
:::

This pattern, "some from here and some from there, without putting back", has a name: the **hypergeometric** distribution.

### When to add and when to multiply

- **Multiply** when you do one thing *and then* another: 4 shirts and 3 trousers make 12 outfits.
- **Add** when you do one thing *or* another, and they cannot both happen: travel by one of 4 trains or one of 3 flights, 7 ways.

```text Example: passwords of 4 or 5 digits
4 digits:   10 x 10 x 10 x 10       = 10,000        multiply inside a password
5 digits:   10 x 10 x 10 x 10 x 10  = 100,000
Either:     10,000 + 100,000        = 110,000       add, a password has one length only
```

## Going deeper

### Deriving inclusion-exclusion, and the exact matching answer

An outcome that lies in exactly $m$ of the events is counted $\binom m1 - \binom m2 + \binom m3 - \dots$ times by the formula. The binomial theorem says $(1-1)^m = 0$, so that alternating sum is exactly 1. Every outcome is counted once, which proves the formula for any number of events.

```text Example: chance that nobody gets their own hat, 4 people
P(a given person matches)      = 1/4      there are C(4,1) = 4 of these    sum = 1
P(two given people match)      = 1/12     C(4,2) = 6                       sum = 1/2
P(three given people match)    = 1/24     C(4,3) = 4                       sum = 1/6
P(all four match)              = 1/24     1                                sum = 1/24
P(at least one) = 1 - 1/2 + 1/6 - 1/24 = 15/24
P(none) = 9/24 = 0.375        check: 9 of the 24 orders of 4 items move every item
```

### When outcomes are not equally likely: throwing versus splitting

Throw 2 distinguishable items at random into 2 boxes. The splits (2,0), (1,1), (0,2) have probabilities 1/4, 1/2, 1/4, not 1/3 each. In general, the chance of a particular split of $n$ items over boxes with probabilities $p_i$ is the **multinomial**:

$$P(n_1, \dots, n_k) = \frac{n!}{n_1! \cdots n_k!}\,p_1^{n_1}\cdots p_k^{n_k}$$

```text Example: load balancing 6 requests over 3 servers at random
Perfect balance (2,2,2):   6!/(2!2!2!) x (1/3)^6 = 90/729 = 12.3%
So 88% of the time a random balancer is uneven, even for 6 requests.
```

This is why real load balancers do not choose purely at random. A small change, picking two servers at random and sending to the less busy one, cuts the worst overload dramatically. For $n$ requests on $n$ servers, the fullest server holds about $\ln n/\ln\ln n$ with one random choice and only about $\ln\ln n/\ln 2$ with two.

```python two_choices.py
import numpy as np
rng = np.random.default_rng(71)
n = 100_000
one = np.bincount(rng.integers(0, n, n), minlength=n).max()
load = np.zeros(n, int)
for a, b in rng.integers(0, n, (n, 2)):
    load[a if load[a] <= load[b] else b] += 1
print("fullest of 100,000 servers:  one random choice", one, "  best of two", load.max())
```

### The birthday problem when days are not equal

Real birthdays cluster, and real hash keys are skewed. The expected number of matching pairs is $\binom k2 \sum p_i^2$, and $\sum p_i^2$ is smallest when all $p_i$ are equal. So **any** unevenness makes collisions more likely. The uniform calculation is the best case, never the worst.

## Traps

- **Counting unequal outcomes as equal.** The sum of two dice has 11 possible values, but 7 is six times as likely as 2.
- **Assuming independence without saying so.** State the assumption, then ask whether it holds.
- **Forgetting "at least" includes more than one.** $P(\text{at least one})$ is not $n \times p$. With 100 tries at 1%, $n p = 1$ but the true chance is $1 - 0.99^{100} = 63\%$.
- **Adding probabilities above 1.** If your sum exceeds 1, the events overlap.

## Practice

:::qa [Counting|1] You flip a fair coin 10 times. What is the probability of at least 2 heads?
Use the complement: subtract 0 heads and exactly 1 head. $P = 1 - \frac{1}{1024} - \frac{10}{1024} = \frac{1013}{1024} \approx 0.989$.
:::

:::qa [Counting|1] A site has 5 independent features, each 99% reliable. What is the chance they all work? What if a page needs 100 of them?
$0.99^5 = 0.951$. For 100 features, $0.99^{100} = 0.366$. Reliability multiplies, so long chains of "pretty reliable" steps fail often. The same arithmetic explains why a 10-step agent whose steps succeed 95% of the time finishes only $0.95^{10} = 60\%$ of its runs.
:::

:::qa [Counting|2] How many people must be in a room before there is a 50% chance that someone shares *your* birthday?
This is a different question from the birthday problem. Each other person misses your birthday with probability 364/365. Solve $1 - (364/365)^k = 0.5$, giving $k = \ln 2 / -\ln(364/365) \approx 253$. You need 253 other people, compared with 23 for any pair.
:::

:::qa [Counting|2] In a random arrangement of the letters of BANANA, what is the chance that all three As are together?
Distinct arrangements: $\frac{6!}{3!\,2!} = 60$ (three As, two Ns). Glue the As into one block: arrange AAA, B, N, N in $\frac{4!}{2!} = 12$ ways. $P = 12/60 = 1/5$. Check: choosing which 3 of the 6 positions hold As gives $\binom63 = 20$ equally likely sets, and 4 of them are consecutive, so $4/20 = 1/5$.
:::

:::qa [Counting|2] You draw 5 cards. What is the probability of a full house (three of one rank, two of another)?
Pick the rank of the triple (13), its suits $\binom43 = 4$, the rank of the pair (12), its suits $\binom42 = 6$. That is $13 \cdot 4 \cdot 12 \cdot 6 = 3744$ hands out of $\binom{52}{5} = 2{,}598{,}960$, or 0.144%. The ranks use $13 \times 12$, not $\binom{13}{2}$, because the triple and the pair play different roles.
:::

:::qa [Counting|3] 100 people board a plane with 100 seats. The first lost their boarding pass and sits at random. Everyone after takes their own seat, or a random free one if it is taken. What is the chance the last person gets their own seat?
1/2. Follow what happens to seat 1 (the first person's) and seat 100. Whenever a displaced passenger chooses at random, seats 1 and 100 are both still free until one of them is chosen. The chain ends when seat 1 is taken (everyone later is fine) or seat 100 is taken (the last person is displaced). By symmetry these are equally likely at every random choice. No middle seat can be left for the last person, because its owner would have taken it.
:::

:::keys Key takeaways
- "At least one" means use the complement.
- Order and repetition pick the counting formula. Be consistent between numerator and denominator.
- Collisions appear at about $\sqrt{n}$ items, because pairs grow as the square.
- Look for symmetry before you calculate.
- Independence is an assumption. Say it out loud.
:::

## References

1. Joseph Blitzstein and Jessica Hwang. [Introduction to Probability, 2nd edition](http://probabilitybook.net). Chapter 1. The authors provide a free online version, and the matching Harvard course is [Stat 110](https://stat110.hsites.harvard.edu/).
