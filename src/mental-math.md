eb: Trading firms · 2 of 12
title: Mental maths, sequences and estimates
lead: The first test at many trading firms is a race: about six seconds for each sum. This page gives you the shortcuts, the patterns behind number sequences, a method for estimating anything, and a trainer with a clock.
meta: Timed trainer included
---
## The question behind this page

"66 times what is 138.6?" You have six seconds. Nobody becomes a trader because of arithmetic. But if it takes all your attention, none is left for the actual question. The aim is to make it automatic.

:::sim mathSim | Trainer · Race the clock | sums, sequences and quick probability
:::

**How to use it.** Do one run every day. Note your score and your slowest type. Read the section on that type, and run again. A good first target is 40 correct in 8 minutes, then 55, then 70. Candidate reports suggest that a net score near 55 passes Optiver's 80-in-8, and that 70 or more is competitive [[1]].

:::warn A wrong answer costs a point
On many of these tests, wrong answers lose marks. Guess only if you can remove at least two of four options.
:::

## Ten shortcuts that cover most sums

### 1. Split one number

```text Break the easier number into parts
47 x 6     = 40x6 + 7x6            = 240 + 42       = 282
38 x 25    = 38 x 100 / 4          = 3800 / 4       = 950
64 x 15    = 64 x 10 + half of it  = 640 + 320      = 960
```

### 2. Difference of squares

If two numbers sit equally far from a round number, use $(a-b)(a+b) = a^2 - b^2$.

```text Works when the middle is easy to square
17 x 23    = 20² - 3²   = 400 - 9     = 391
48 x 52    = 50² - 2²   = 2500 - 4    = 2496
```

### 3. Squares

```text Ending in 5:  multiply the first digit by one more, then write 25
35²  -> 3x4 = 12  -> 1225          85²  -> 8x9 = 72  -> 7225
Near 50:  25 + distance, then distance squared
53²  -> 25+3 = 28, 3² = 09  -> 2809     47²  -> 25-3 = 22, 09  -> 2209
Any other:  a² = (a-d)(a+d) + d²
68²  = 66 x 70 + 4 = 4624
```

### 4. Multiply by 11, 9, 5

```text
53 x 11  -> 5 (5+3) 3        = 583
76 x 9   = 760 - 76          = 684
86 x 5   = 860 / 2           = 430
```

### 5. Two numbers just below 100

```text 97 x 94
Below 100 by:   3 and 6
First part:     97 - 6 = 91          (or 94 - 3)
Second part:    3 x 6 = 18
Answer:         9118
```

### 6. Dividing: turn it into multiplying

```text
138.6 / 66    66 x 2 = 132, 6.6 left = 66 x 0.1        -> 2.1
7 / 0.35      multiply both by 100: 700 / 35           -> 20
225 / 12      225/3 = 75, 75/4                         -> 18.75
```

### 7. Percentages can be swapped

```text
16% of 25  = 25% of 16  = 4
35% of 80  = 3.5 x 8    = 28
```

### 8. Know these fractions

| Fraction | Decimal | Fraction | Decimal |
|---|---|---|---|
| 1/3 | 0.333 | 1/9 | 0.111 |
| 1/6 | 0.167 | 1/11 | 0.0909 |
| 1/7 | 0.142857 | 1/12 | 0.0833 |
| 2/7 | 0.285714 | 1/13 | 0.0769 |
| 1/8 | 0.125 | 1/16 | 0.0625 |
| 3/8 | 0.375 | 1/17 | 0.0588 |

All sevenths use the same six digits in a circle: 142857, 285714, 428571.

### 9. Comparing fractions

Cross-multiply. Which is larger, 7/11 or 5/8? $7 \times 8 = 56$ and $5 \times 11 = 55$. The first is larger, just.

### 10. Remove wrong options

Look at the last digit and the size before you calculate.

```text 73 x 48 = ?     A) 3404   B) 3504   C) 3506   D) 4504
Last digit: 3 x 8 = 24, so it ends in 4.       C is out.
Size: 70 x 50 = 3500.                          D is out.
A or B: 73 x 48 = 73 x 50 - 146 = 3650 - 146 = 3504.   B
```

## Number sequences

You see a row of numbers and give the next one. Do not search for a clever rule. Go through a fixed list, from common to rare.

:::flow The order in which to test ideas. Leave a sequence after about 90 seconds. Click a box.
n a b 15 90 130 60 | 1. Differences | gaps between terms | Write the gaps. If they are constant or follow a pattern, you are done. Then try gaps of gaps.
n b b 180 90 130 60 | 2. Ratios | divide neighbours | Look for a constant ratio, or for a ratio that grows: x2, x3, x4.
n c a 345 90 140 60 | 3. Two in one | every second term | If the numbers jump up and down, read the odd and the even places separately.
n d a 520 90 140 60 | 4. Built from earlier | sum of last two | Try a+b, a×b, 2a+b, and "last term x k, plus something".
n e t 695 90 110 60 | 5. Special | squares, primes | Squares, cubes, primes, factorials, or one of them plus or minus one.
e a b
e b c
e c d
e d e
:::

```text One example for each step
Differences       3, 7, 13, 21, 31        gaps 4, 6, 8, 10          -> next gap 12:   43
Ratios            2, 4, 12, 48            x2, x3, x4                -> x5:            240
Two in one        5, 20, 8, 17, 11, 14    5,8,11 and 20,17,14       -> next is        14
Built from        2, 5, 12, 29, 70        2 x last + the one before -> 140 + 29:      169
Special           2, 5, 10, 17, 26        squares plus one          -> 36 + 1:        37
Mixed             1, 2, 6, 15, 31         gaps 1, 4, 9, 16: squares -> 31 + 25:       56
```

**When the terms are fractions,** write them with a common pattern first. $\frac12, \frac23, \frac34$ is easy. The same numbers as $\frac12, \frac46, \frac{9}{12}$ look like nonsense until you simplify them.

## Estimating things you do not know

"How many petrol stations are there in Mumbai?" They want a method, a number and an honest range.

:::walk
1. **Break it into parts** that you can guess: people, cars per person, fills per month, cars served per day.
2. **Round hard.** Use 20 million, not 20.7 million.
3. **Multiply** the parts and say the result.
4. **Check it from another side.** Area divided by the distance between stations, for example.
5. **Give a 90% range.** Ask yourself: would I be shocked if the truth were outside it?
:::

```text Petrol stations in Mumbai, worked aloud
People                       about 20 million
Vehicles                     1 for every 5 people              = 4 million
Fills                        each about 3 times a month        = 12 million fills a month
                                                               = 400,000 a day
One station                  1,000 fills a day (4 pumps, 1 every 4 minutes, 16 hours)
Stations                     400,000 / 1,000                   = 400
Range                        150 to 1,000, with 90% confidence
```

The number may be wrong. The parts are visible, so the interviewer can argue with one of them, and you can fix it. That is the point.

### Ranges: the commonest mistake is too narrow

When people give "90%" ranges for things they do not know, far fewer than nine in ten contain the truth. Widen yours until it feels slightly silly. If the unknown can vary by many times, think in multiples: "400, give or take a factor of 2.5" is 160 to 1,000.

Some tests score ranges by *lower ÷ upper*, if the truth is inside [[1]]. Then width has a price, and there is a best choice.

```text Which range should you give?   Score = lower / upper if it contains the truth, otherwise 0
Narrow   300 to 500     score 0.60     chance it is right 40%     average 0.24
Middle   200 to 700     score 0.29     chance it is right 75%     average 0.21
Wide     100 to 2,000   score 0.05     chance it is right 97%     average 0.05
Under this rule a fairly narrow range wins. Always read the scoring rule first.
```

## Quick probability, without paper

| Question | Think | Answer |
|---|---|---|
| At least one six in 4 rolls | $1 - (5/6)^4$ | 52% |
| Two cards of the same suit | the second must match: 12/51 | 23.5% |
| Sum of two dice is 9 or more | 4 + 3 + 2 + 1 of 36 | 28% |
| At least one pair of birthdays, 23 people | $\frac{23^2}{2 \times 365}$ in the exponent | 51% |
| Something with chance 1/n, tried n times | $1 - e^{-1}$ | 63% |
| $1.01^{70}$ | rule of 72 | about 2 |
| $0.99^{100}$ | $e^{-1}$ | about 0.37 |

## A practice routine that works

1. **Warm up**, two minutes: tables from 12 to 19. Most people never learned them.
2. **One timed run** in the trainer, eight minutes.
3. **Fix one weakness**, five minutes: ten sums of your slowest type, with no clock.
4. **Once a week**, do a run when you are tired. The real test does not wait for a good day.

## Traps

- **Perfecting one question.** All questions count the same. Skip or guess after ten seconds.
- **Working from right to left**, as in school. From left to right you get the size first, and that often decides between options.
- **Practising only sums.** Sequences and ranges improve quickly, because few people practise them.

## Practice

:::qa [Mental maths|1] Without paper: 24 × 35, 96 × 97, and 45% of 220.
$24 \times 35 = 12 \times 70 = 840$. $96 \times 97$: 4 and 3 below, so $93$ and $12$: 9312. $45\%$ of 220 is half (110) minus 5% (11), so 99.
:::

:::qa [Mental maths|1] What comes next: 1, 1, 2, 3, 5, 8, 13?
21. Each term is the sum of the two before it.
:::

:::qa [Mental maths|2] What comes next: 4, 9, 19, 39, 79?
159. Each term is twice the last, plus 1. The gaps 5, 10, 20, 40 double, which is another way to see it.
:::

:::qa [Mental maths|2] What comes next: 3, 4, 8, 17, 33?
58. The gaps are 1, 4, 9, 16, so the next gap is 25.
:::

:::qa [Mental maths|2] Which is larger, $\sqrt{10}$ or $\pi$?
$\pi^2 = 9.87$, which is less than 10. So $\sqrt{10} = 3.162$ is larger.
:::

:::qa [Mental maths|3] Which is larger, $e^\pi$ or $\pi^e$?
$e^\pi$. Take logs of both and divide by $\pi e$: compare $\frac{1}{e}$ with $\frac{\ln\pi}{\pi}$. The function $\frac{\ln x}{x}$ is highest at $x = e$, where it equals $1/e$. So $e^\pi = 23.1$ beats $\pi^e = 22.5$.
:::

:::qa [Mental maths|3] Estimate $\sqrt{1.03}$ and $1.02^{10}$ to three decimals.
For small $x$, $\sqrt{1+x} \approx 1 + \frac{x}{2} - \frac{x^2}{8}$, so $1 + 0.015 - 0.0001 = 1.0149$. And $1.02^{10} \approx 1 + 0.2 + 45(0.0004) + 120(0.000008) = 1.219$, from the binomial expansion.
:::

:::keys Key takeaways
- Fifteen minutes a day beats two hours on Sunday.
- Size first, last digit second, exact sum third.
- Sequences: gaps, ratios, two in one, earlier terms, special numbers.
- An estimate is a method, a number and an honest range.
:::

## References

1. QuantVault. [Optiver online assessment](https://quantvault.org/optiver-online-assessment.html). Candidate-reported scoring: plus one for a right answer, minus one for a wrong one, and a pass line near 55 net on the arithmetic test. It also describes the sequences and intervals modules.
2. techinterview.org. [Optiver trading game rounds](https://www.techinterview.org/post/3233476019/optiver-trading-game-rounds/). Describes the arithmetic test as covering two-digit multiplication, decimals, fractions and percentages.
