eb: Get started
title: How to answer out loud
lead: Knowing the statistics is half of the interview. The other half is showing your reasoning in an order the interviewer can follow. This page gives one structure for computation questions, one for explanation questions and one for open cases, and maps them to what each kind of company asks.
meta: 3 answer structures | Company map
---
## Why structure wins

Two candidates both get 6 for "expected flips to see two heads in a row". The first says "6, I remember that one". The second defines the states, writes two equations, solves them, and checks the answer against a simpler case. Only the second one has shown they can solve the next question, which they have not seen. Interviewers score the reasoning because it predicts performance on new problems.

## Structure 1: computation questions

:::flow The five steps for any question with a numeric answer.
n a b 15 20 130 74 | 1 Clarify | rules, what is; random, what is asked | Restate the problem in your own words. Ask about replacement, fairness, independence and ordering. A wrong reading is the most common way to fail an easy question.
n b b 165 20 130 74 | 2 Define | events, random; variables | Name things: 'Let X be the number of flips until HH.' Once named, most problems become a known pattern.
n c a 315 20 130 74 | 3 Choose a tool | complement, Bayes,; linearity, states | Say which tool and why, before using it. If it does not work, say so and switch.
n d t 465 20 130 74 | 4 Compute | out loud, exact; fractions | Keep fractions until the end. Talk while you write.
n e r 615 20 130 74 | 5 Check | limits, simulation,; size | Try an extreme value, a small case, or describe a simulation that would confirm it.
e a b
e b c
e c d
e d e
:::

Here is the structure on a question that is often asked.

```text Example: two dice, at least one six
Q: I roll two dice and tell you at least one is a six. What is the chance both are sixes?

1 Clarify   "At least one is a six" was told to me after someone looked at both dice.
            It is not "the first die is a six". Those give different answers.
2 Define    A = both sixes.  B = at least one six.  I want P(A | B).
3 Tool      Definition of conditional probability: P(A | B) = P(A and B) / P(B).
4 Compute   A is inside B, so P(A and B) = P(A) = 1/36.
            P(B) = 1 - (5/6)(5/6) = 11/36.
            P(A | B) = (1/36) / (11/36) = 1/11.
5 Check     List the outcomes with a six: 11 of them, one is (6,6). Yes, 1/11.
            If I had been told "the FIRST die is a six", it would be 1/6.
```

Step 5 also shows the interviewer that you know the variant they were about to ask.

### Choosing the tool

| The question says | Try first | Example |
|---|---|---|
| "at least one" | the complement, $1 - P(\text{none})$ | a birthday shared in a room |
| "given that", "you observe" | Bayes' rule or the definition of conditional probability | test accuracy, spam filters |
| "expected number of ..." that you can count | indicator variables and linearity | matching hats, empty boxes |
| "expected time until ..." | first-step analysis (equations between states) | flips until HH, random walks |
| "maximum" or "minimum" of several | the distribution function, $P(\max \le x) = F(x)^n$ | best of three dice |
| "how many arrivals in a period" | Poisson process | tickets per hour |
| "sum or average of many" | the central limit theorem | average order value |
| a symmetric setup | argue by symmetry, compute nothing | "is the last card an ace?" |

## Structure 2: "explain X" questions

Use four sentences, in this order.

:::walk
1. **What question it answers**, in everyday words.
2. **What it is**, precisely, in one sentence.
3. **A concrete example** with numbers.
4. **What it does not mean**, or when it fails.
:::

:::say Example: "Explain a p-value to a product manager"
"It answers: if this change did nothing at all, how surprising would our result be? Precisely, it is the probability of seeing a difference at least this large when the true difference is zero. We saw a 2% lift with a p-value of 0.03, so a useless change would show a gap this big about 3 times in 100. It is not a 97% chance that the feature works, and it says nothing about whether 2% is worth shipping."
:::

The last sentence matters most. It is where wrong answers usually are.

## Structure 3: open cases

For "metric X dropped", "should we ship", and "how would you measure" questions.

:::flow From a vague prompt to a decision. Each step ends with something you say aloud.
n a b 15 15 160 64 | Goal | who decides what? | Ask what decision this analysis supports. The same data can answer different questions.
n b b 205 15 160 64 | Metric | primary + guardrails | Name one primary metric, and guardrail metrics that must not get worse, such as latency, refunds or unsubscribes.
n c a 395 15 160 64 | Design | experiment if possible | Randomise if you can. If you cannot, say which causal method replaces it and what it assumes.
n d t 585 15 160 64 | Analyse | size, test, interval | Give the effect with an interval, not only a p-value.
n e r 585 115 160 64 | Stress-test | bias, segments, time | What could make this wrong? Sample ratio mismatch, novelty, peeking, Simpson's paradox.
n f t 395 115 160 64 | Decide | ship, iterate or stop | Commit to a recommendation and say what evidence would change your mind.
e a b
e b c
e c d
e d e
e e f
:::

The commonest failure in open cases is ending without a recommendation. "It depends" is a fine beginning and a poor ending.

## What each kind of interview tests

Formats differ by team and change every year, so treat this as a guide to emphasis and confirm the rounds with your recruiter.

| Role | Emphasis | Pages to know best |
|---|---|---|
| Product data scientist (big tech) | Probability and statistics inside a product story, A/B tests, metric cases. A 2025 Meta loop reported on Glassdoor had a statistics round with a z-score computed by hand, and a separate product case round [[1]] | [Testing](#testing), [A/B testing](#ab-testing), [Scenarios](#scenarios) |
| ML engineer or applied scientist | Bias and variance, likelihood, metrics, calibration, regression assumptions, drift | [Estimation](#estimation), [Regression](#regression), [ML statistics](#ml-stats) |
| Applied AI or LLM engineer | Evaluating with noise, judge agreement, sampling and temperature, pass rates across repeated runs | [LLM statistics](#llm-stats), [Intervals](#intervals) |
| Quant trader | Expected value, betting and market-making games, fast mental arithmetic [[2]] | [Trading firms section](#trading-guide), [Puzzles](#puzzles) |
| Quant researcher | All of probability, regression in depth, research judgement such as overfitting a signal [[3]] | [Signals](#alpha-research), [Linear algebra](#linear-algebra), [Regression](#regression) |

Jane Street publishes its own guide to the probability, expected value and market-making ideas it asks about [[4]]. If you are interviewing there, read it.

## When you are stuck

1. **Solve a smaller case.** Three doors instead of a hundred, two dice instead of ten. Look for the pattern.
2. **Go to the extremes.** What if $p = 0$, or $n$ is huge? An answer that breaks at the extremes is wrong.
3. **Describe a simulation.** "I would draw a million samples and count." That gives a definition of the quantity, and often the solution.
4. **Say what you know.** "By symmetry it is at least 1/2." A bound earns partial credit, and silence earns none.
5. **Ask for a hint precisely.** "I have set up the recursion but it has two unknowns. Am I missing a relation between them?" That shows progress.

## Habits that cost offers

- Giving a number with no interval or uncertainty when the data is a sample.
- Saying "statistically significant" and stopping, with no effect size and no decision.
- Assuming independence silently. Say "assuming users are independent" and the interviewer will tell you if they are not.
- Naming a method with no reason. "I'd use XGBoost" or "I'd use a t-test" invites "why?" and you should answer it before it is asked.
- Bluffing. "I haven't used that test. From its name I would guess it compares ranks" is a good answer.

:::keys Key takeaways
- Computation: clarify, define, choose a tool, compute, check.
- Explanation: question it answers, precise definition, example, what it does not mean.
- Case: goal, metric, design, analysis, stress-test, decision.
- Always end with a check or a recommendation.
:::

## References

1. Glassdoor. [Meta data science interview reports](https://static.glassdoor.com.br/Interview/Meta-Data-Science-Interview-Questions-EI_IE40772.0,4_KO5,17_IP4.htm). The April 2025 London report describes four core interviews. Self-reported by candidates.
2. Exponent. [Quant trader interview questions and prep](https://www.tryexponent.com/blog/quant-trader-interview-guide). 2026. Groups questions into probability and expected value, mental maths, market making and brainteasers.
3. Exponent. [Quant researcher interview questions and prep](https://www.tryexponent.com/blog/quant-researcher-interview-guide). 2026.
4. Jane Street. [Probability and markets](https://www.janestreet.com/probability-markets/). The firm's own preparation guide.
