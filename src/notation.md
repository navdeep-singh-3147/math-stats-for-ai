eb: Get started
title: How to read the notation
lead: Mathematical notation is shorthand, not a harder kind of thinking. Every symbol replaces a few ordinary words. This page teaches you to turn a formula back into a sentence, one small step at a time.
meta: No prior knowledge assumed
---
## Why formulas look hard

A formula packs a whole sentence into one line. This one has about fifteen words in it:

$$\bar x = \frac{1}{n}\sum_{i=1}^{n} x_i$$

"The average is what you get when you add all the values and divide by how many there are." You already knew that. Only the packing was new.

:::note Help is built into every page
**Click any formula inside a sentence**, such as $P(A \mid B)$, to see it in words and what each symbol means. The main formulas have this written underneath, with a small example. Each topic page also starts with a list of its symbols.
:::

## Four steps to read any formula

:::flow Do these in order. Do not read a formula from left to right like a sentence. Click a box.
n a b 15 20 160 60 | 1. Find the = sign | what is it about? | The left side is the thing being explained. The right side is the recipe for it.
n b b 205 20 160 60 | 2. Name the letters | one by one | Write down what each letter stands for. If you skip this step, nothing else will help.
n c a 395 20 160 60 | 3. Work inside out | brackets first | Start at the innermost bracket and work outwards, as a computer would.
n d t 585 20 160 60 | 4. Put in numbers | tiny ones | Use two or three small numbers. If you can calculate it once, you understand it.
e a b
e b c
e c d
:::

Now the steps on a formula that frightens people, the sample variance:

$$s^2 = \frac{1}{n-1}\sum_{i=1}^{n} (x_i - \bar x)^2$$

:::walk
1. **Find the = sign.** It explains $s^2$, the variance: how spread out the data is.
2. **Name the letters.** $x_i$ is each value, $\bar x$ is their average, and $n$ is how many there are.
3. **Work inside out.** $x_i - \bar x$ is how far one value is from the average. The small 2 squares it. $\sum$ adds that up over all values. $\frac{1}{n-1}$ divides by one less than the count.
4. **Put in numbers.** Values 2, 4, 9.
:::

```text The numbers for step 4
Average           (2 + 4 + 9) / 3                 = 5
Distances         2 - 5 = -3,   4 - 5 = -1,   9 - 5 = 4
Squared           9,   1,   16
Added             26
Divided by n - 1  26 / 2                          = 13
```

If you write code, a formula is a small program. The big $\sum$ is a loop:

```python notation_loop.py
x = [2, 4, 9]
n = len(x)
x_bar = sum(x) / n                      # x with a bar: the average

total = 0
for x_i in x:                           # the big sigma, with i = 1 to n
    total += (x_i - x_bar) ** 2         # what stands to the right of the sigma
s2 = total / (n - 1)                    # the fraction in front
print("average", x_bar, "  variance", s2)
```

## Letters: capital, small and Greek

There is a system behind the letters.

| Kind | Example | Meaning |
|---|---|---|
| **Capital letter** | $X$ | A random quantity, before you know its value: "tomorrow's sales" |
| **Small letter** | $x$ | One actual value: "₹500" |
| **Greek letter** | $\mu, \sigma, \theta$ | The truth, which you never see directly |
| **Ordinary letter** | $\bar x, s$ | What you calculated from data |

So $P(X = x)$ is not silly. It says "the chance that tomorrow's sales, $X$, turn out to be exactly this value, $x$". For a die, $P(X = 3) = 1/6$.

## Small marks around a letter

A mark changes the meaning of the letter that it sits on.

| You see | Say | Meaning | Example |
|---|---|---|---|
| $\bar x$ | x bar | the average of the data | values 2, 4, 9 give $\bar x = 5$ |
| $\hat p$ | p hat | an estimate from data | 30 of 100 clicked, so $\hat p = 0.30$ |
| $x_i$ | x sub i | the value at position i | in 2, 4, 9 the value $x_2$ is 4 |
| $x^2$ | x squared | x times x | $5^2 = 25$ |
| $\sigma_X$ | sigma X | the sigma that belongs to X | |
| $H_0$ | H nought | the hypothesis "nothing is going on" | |
| $f^*$ | f star | the best choice of f | |
| $f'$ | f prime | the slope of f | the slope of $x^2$ at 3 is 6 |
| $\bar H$ | not H | on an event, a bar means "it does not happen" | |

:::tip Down is a name tag, up is an action
A small number **below** a letter only says *which one*: $x_2$ is the second x. A small number **above** says *do something*: $x^2$ is x times x.
:::

## Big symbols that mean "repeat"

| Symbol | Say | What to do | Example with 2, 4, 9 |
|---|---|---|---|
| $\sum_{i=1}^{3} x_i$ | the sum | add them | 2 + 4 + 9 = 15 |
| $\prod_{i=1}^{3} x_i$ | the product | multiply them | 2 × 4 × 9 = 72 |
| $\int_a^b f(x)\,dx$ | the integral | add very thin slices: an area | |

**Read the small print.** Below the symbol is where to start, and above is where to stop. If only a letter stands below, as in $\sum_x$, it means "for every possible x". The $dx$ at the end of an integral is the width of one thin slice.

## P, E and Var: three questions about X

These look like multiplication, but they are questions. The brackets hold what you ask about.

| You see | The question | Example: one fair die |
|---|---|---|
| $P(X > 4)$ | How likely is this? | 2 of 6 faces: 33% |
| $E[X]$ | What is the average in the long run? | 3.5 |
| $\mathrm{Var}(X)$ | How spread out is it, in squared units? | 2.92 |
| $\mathrm{sd}(X)$ or $\sigma$ | How spread out is it, in normal units? | 1.71 |
| $\mathrm{Cov}(X, Y)$ | Do these two rise and fall together? | two separate dice: 0 |

**The upright bar means "given".** $E[X \mid X > 4]$ is "the average roll, looking only at rolls above 4", which is 5.5. Whatever stands to the right of the bar is something you already know.

## Comparing and connecting

| Symbol | Read it as | Example |
|---|---|---|
| $\approx$ | is about | $\pi \approx 3.14$ |
| $\le$, $\ge$ | at most, at least | $P(A) \le 1$ |
| $\ne$ | is not equal to | $3 \ne 4$ |
| $\sim$ | follows this distribution | $X \sim N(0, 1)$: X is normal, with mean 0 and variance 1 |
| $\propto$ | is proportional to | the cost of apples $\propto$ their weight |
| $\to$ | gets closer and closer to | $1/n \to 0$ as n grows |
| $\in$ | is one of | $3 \in \{1, 2, 3\}$ |
| $\cap$, $\cup$ | and, or | $A \cup B$: at least one of them happens |
| $\pm$ | go this far both ways | $50 \pm 4$ is 46 to 54 |
| $\Rightarrow$ | therefore | |

## Counting and logs

| You see | Say | Example |
|---|---|---|
| $n!$ | n factorial | $4! = 4 \times 3 \times 2 \times 1 = 24$ |
| $\binom{5}{2}$ | 5 choose 2 | 10 ways to pick 2 people from 5 |
| $e^x$ or $\exp(x)$ | e to the x | $e^1 = 2.718$ |
| $\ln x$ | natural log of x | $\ln 2.718 = 1$: it undoes $e^x$ |
| $\lvert x \rvert$ | the size of x | $\lvert -3 \rvert = 3$ |
| $\arg\max$ | the input that wins | the best price, not the profit it brings |

## Greek letters

| Letter | Say | Usually means |
|---|---|---|
| $\mu$ | mew | the true average |
| $\sigma$ | sigma | the true standard deviation. $\sigma^2$ is the variance |
| $\lambda$ | lambda | a rate: 3 calls an hour. In machine learning, the strength of a penalty |
| $\theta$ | theta | any number you want to learn |
| $\alpha$ | alpha | the false alarm rate you accept |
| $\beta$ | beta | a coefficient. In testing, the chance of missing a real effect |
| $\rho$ | row | correlation |
| $\varepsilon$ | epsilon | random error, or a very small number |
| $\delta$ | delta | a difference |
| $\tau$ | tow | a true effect, or the spread between groups |
| $\chi^2$ | kai squared | the distribution used for tables of counts |
| $\Phi$ | fie | the share of a normal curve that lies to the left |
| $\Sigma$ | capital sigma | a covariance matrix. The larger $\sum$ means "add up" |

## Pairs that people mix up

Each pair looks alike, and means something different.

```text The average of squares, or the square of the average?
Values 1 and 3, equally likely.
E[X²]    square first, then average:    (1 + 9) / 2  = 5
(E[X])²  average first, then square:    2²           = 4
The difference, 5 - 4 = 1, is exactly the variance.
```

```text Which side of the bar?
P(rain | clouds)     of the cloudy days, how many have rain?     perhaps 40%
P(clouds | rain)     of the rainy days, how many have clouds?    nearly 100%
```

```text Standard deviation or standard error?
sigma            how different PEOPLE are from each other:      20 kg
sigma / sqrt(n)  how far the AVERAGE of 100 people may be off:   2 kg
```

```text What does "to the power -1" mean?
On a number      5⁻¹ = 1/5 = 0.2
On a matrix      A⁻¹ is the matrix that undoes A
On a function    F⁻¹(0.9) runs F backwards: which value has 90% below it?
```

### One letter, several jobs

There are more ideas than letters, so letters are reused. Look at the sentence around them.

| Letter | Can mean |
|---|---|
| $p$ | a true rate, a p-value, or a density |
| $\pi$ | 3.14, or the long-run share of time in a state, or a policy |
| $\beta$ | a regression coefficient, or the chance of a missed effect |
| $T$ | a waiting time, a treatment, or a temperature |
| $N$ | a normal distribution when brackets follow, otherwise a count |

The symbol list at the top of each page tells you which meaning is used there.

## Decode three famous formulas

### The 95% confidence interval

$$\bar x \pm 1.96\,\frac{s}{\sqrt n}$$

Work inside out. $\frac{s}{\sqrt n}$ is how far the average may be off. Times 1.96, because 95% of a normal curve lies within 1.96 standard deviations. $\pm$ says to go that far both ways.

### Bayes' rule

$$P(H \mid E) = \frac{P(E \mid H)\,P(H)}{P(E)}$$

Do not start with the fraction. Start by naming: $H$ is "the patient is ill", and $E$ is "the test is positive". Now every piece is a plain question.

| Piece | In words | Number |
|---|---|---|
| $P(H)$ | How many are ill? | 1% |
| $P(E \mid H)$ | If ill, how often is the test positive? | 90% |
| $P(E)$ | How many test positive in total? | 10% |
| $P(H \mid E)$ | If positive, how likely to be ill? | 0.90 × 0.01 / 0.10 = 9% |

### The likelihood

$$L(p) = \prod_{i=1}^{n} p^{x_i}(1-p)^{1-x_i}$$

It looks terrible because of the powers. But $x_i$ can only be 1 or 0, so each power is just a switch.

```text The powers are switches
x = 1 (clicked):     p¹ x (1-p)⁰  =  p x 1        = p
x = 0 (no click):    p⁰ x (1-p)¹  =  1 x (1-p)    = 1 - p

Data: click, no click, click.    L(p) = p x (1-p) x p
At p = 0.6:                             0.6 x 0.4 x 0.6 = 0.144
```

## Practise in both directions

:::qa [Math basics|1] Say this in words: $P(X \ge 2) = 1 - P(X = 0) - P(X = 1)$
"The chance of at least two is one, minus the chance of none, minus the chance of exactly one." It is often easier to remove what you do *not* want.
:::

:::qa [Math basics|1] What is $\sum_{i=1}^{4} i^2$?
Put 1, 2, 3 and 4 in place of $i$, square each, and add: $1 + 4 + 9 + 16 = 30$.
:::

:::qa [Math basics|1] Write in notation: "the average spend of customers who used a coupon".
Name the letters first. $Y$ is spend, and $C = 1$ means that a coupon was used. Then it is $E[Y \mid C = 1]$.
:::

:::qa [Math basics|2] What is the difference between $\mu$, $\bar X$ and $\bar x$?
$\mu$ is the true average of everybody, fixed and unknown. $\bar X$ is the average of a sample that you have not taken yet, so it is random. $\bar x$ is the number you got, such as 52.3.
:::

:::qa [Math basics|2] Read this aloud: $\hat\theta = \arg\max_\theta \sum_{i=1}^{n} \ln f(x_i \mid \theta)$
"Our estimate of theta is the value of theta that makes the total log-probability of the data as large as possible." This is maximum likelihood. Inside out: how likely is each observation, take the log, add them up, and choose the theta with the highest total.
:::

:::keys Key takeaways
- Name every letter before you do anything else.
- Work from the innermost bracket outwards, then try tiny numbers.
- Capital: random. Small: a value. Greek: the truth. Hat: an estimate.
- $\sum$ is a loop. The upright bar means "given".
:::
