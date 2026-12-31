eb: Get started
title: Introduction
lead: Statistics and probability from first principles to senior interview level: one concept per page, each with the mechanism, worked examples, code that was run, traps, and the words to say out loud.
meta: Start here
---
## What these docs prepare you for

Interviewers ask about statistics in four different ways, and most people prepare for only one of them.

1. **Compute it.** "What is the expected number of flips to see two heads in a row?" There is one right number.
2. **Explain it.** "Explain a p-value to a product manager." You need correct words, not formulas.
3. **Apply it.** "Checkout conversion rose 2% but average order value fell. Do you ship?" There is no single right answer, only good reasoning.
4. **Defend it.** "Why a t-test there? What if users are not independent?" This is the follow-up that separates levels.

Every topic page here covers all four. The Interviews section then lets you rehearse them.

:::flow The seven sections and how they build on each other. Click a box.
n a b 20 90 110 70 | Get started | 4 pages | How to read the notation, the maths you need first, how to structure an answer out loud, and what each type of company tests.
n b t 165 20 130 70 | Probability | 8 pages | Counting, Bayes, random variables, distributions, limit theorems, random processes and puzzles. Everything a quant or ML screen asks.
n c t 165 160 130 70 | Statistics | 11 pages | Sampling, estimation, intervals, tests, ANOVA, Bayesian inference, several variables at once, regression, count models, time series. Going from data back to the truth.
n d a 330 90 120 70 | Applied | 7 pages | A/B testing, bandits, causal inference, statistics for ML and LLM systems, simulation. Where senior interviews spend most of their time.
n g r 485 20 120 70 | Trading firms | 12 pages | For quant trader and researcher roles: mental maths, betting and market-making games, options, linear algebra, stochastic calculus, signals, coding, hard problems and mocks. Skip it for other roles.
n e r 485 160 120 70 | Interviews | 4 pages | Scenarios with full answers, mock interviews with follow-ups, the question bank and the drill.
n f bx 640 90 105 70 | Practice | 3 pages | Study plan, formula sheet, glossary.
e a b
e a c
e b d
e c d
e d g
e d e
e g f
e e f
:::

## Probability first, then statistics

Learn probability first. The two subjects ask opposite questions about the same world, and the second depends on the first.

```text The same coin, asked in both directions
Probability   You KNOW the coin is fair. What data will you see?
              P(8 or more heads in 10 flips) = 56/1024 = 5.5%

Statistics    You SAW 8 heads in 10 flips. What can you say about the coin?
              The p-value for "is it fair?" is that same 5.5%, doubled for two sides: 11%.
```

The statistics answer is a probability calculation, run on an assumed truth. This is true throughout:

| To understand this in statistics | You first need this from probability |
|---|---|
| Standard error, confidence interval | Variance of a sum, central limit theorem |
| p-value, power | Distributions, conditional probability |
| Maximum likelihood | The formula of each distribution |
| Bayesian inference | Bayes' rule, Beta and Gamma |
| Regression | Expectation, covariance, conditional expectation |
| Clustered errors in A/B tests | Law of total variance |

You do not need *all* of probability first. Counting, Bayes, random variables, distributions and limit theorems are enough to begin statistics. Random walks, Markov chains and the puzzles can wait, unless you are interviewing for quant roles, where they come early. For those, start with [How trading firms interview](#trading-guide).

## How each topic page is built

:::walk
1. **The question behind the topic**, in a situation you could meet at work.
2. **How it works, step by step**, in plain words. A technical term is explained where it first appears.
3. **Worked examples** in boxes right under the idea they explain, with every line of arithmetic shown.
4. **Code that was run.** Every Python block with a file name was executed when this site was built, and the output shown below it is the real output.
5. **A simulator**, where seeing the behaviour is faster than reading about it.
6. **Say it in the interview**: a spoken answer of about 30 seconds.
7. **Traps**: what candidates get wrong and what the interviewer asks next.
8. **Practice questions** with hidden answers. Say yours aloud before you open one.
9. **Worked by hand**: full examples solved slowly, one small step at a time. If a page feels fast, read this part first.
10. **Going deeper**: derivations, proofs and the harder follow-ups. Skip it on a first reading, and return to it for senior, research or quant interviews.
:::

## Conventions

| Notation | Read it as |
|---|---|
| $P(A)$ | the probability that event $A$ happens |
| $P(A \mid B)$ | the probability of $A$, given that we know $B$ happened |
| $E[X]$, $\mathrm{Var}(X)$ | the long-run average of $X$; the average squared distance from that average |
| $X \sim \text{Poisson}(\lambda)$ | $X$ follows the Poisson distribution with rate $\lambda$ |
| $\hat\theta$ | an estimate, computed from data, of the unknown true value $\theta$ |
| $\Phi(z)$ | the probability that a standard normal value is below $z$ |
| $\bar X$, $s$, $n$ | sample mean, sample standard deviation, sample size |

- **Data in the examples** is made up unless a source is cited, but sized like real product data.
- **Code** needs Python with NumPy, SciPy and occasionally statsmodels or scikit-learn. Random seeds are fixed, so you should get close to the same output.
- **Keyboard:** `Ctrl` or `⌘` + `.` toggles the sidebar. The search box finds page titles and headings.

:::tip Where to go next
If symbols such as $\sum$ or $P(A \mid B)$ slow you down, start with [How to read the notation](#notation), then [The maths you need first](#math-basics). On every page you can click a formula inside the text to see it in words. Otherwise read [How to answer out loud](#answer-method), which takes ten minutes and applies to every other page. If your interview is less than two weeks away, go to the [Study plan](#study-plan) and pick the short track.
:::
