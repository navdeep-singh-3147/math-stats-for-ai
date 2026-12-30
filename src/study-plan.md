eb: Practice · 1 of 3
title: Study plan
lead: Two tracks: six weeks to build real depth, or twelve days before an interview. Each session has one page to learn, one thing to do with a pen or code, and a check that tells you whether you may move on.
meta: 6-week track | 12-day track
---
## Find your starting point

Answer these five aloud. Give yourself a point only if you can explain *why*.

:::qa 1. A test is 95% accurate both ways and 1% of people are sick. You test positive. What is the chance you are sick?
About 16%. If you said 95%, start at [Conditional probability](#conditional).
:::

:::qa 2. What does a p-value of 0.03 mean?
If there were no effect, a result at least this extreme would occur 3% of the time. If you said "3% chance the null is true", start at [Testing](#testing).
:::

:::qa 3. How many flips until two heads in a row, on average?
6. If you had no method, start at [Random variables](#random-variables).
:::

:::qa 4. You randomise by user and analyse clicks per page view. What is wrong?
Views from one user are correlated, so the error bars are too small. Start at [A/B testing, the hard parts](#ab-advanced) if this was new.
:::

:::qa 5. You add a control variable that the treatment itself affects. What happens?
You remove part of the effect, or create bias. See [Causal inference](#causal).
:::

**0 to 2 points:** the six-week track from week 1. **3 to 4:** start at week 3. **5:** go to [Scenarios](#scenarios) and [Drill mode](#drill), and use the pages to fill gaps.

## Six-week track

About 60 to 75 minutes a day, five days a week. If the symbols are unfamiliar, spend the first two days on [How to read the notation](#notation) and [The maths you need first](#math-basics). Week 4 is the longest, so give it an extra weekend if you need one.

| Week | Pages | Do this | Move on when you can |
|---|---|---|---|
| 1 | [Counting](#counting), [Conditional](#conditional), [Random variables](#random-variables) | Solve each worked example again from a blank page | Solve a Bayes problem in counts and in odds, and find an expectation with indicators |
| 2 | [Distributions](#distributions), [Joint](#joint), [Limit theorems](#limit-theorems) | Draw the distribution map from memory | Name the distribution from a story in 10 seconds; say when the CLT fails |
| 3 | [Sampling](#sampling), [Estimation](#estimation), [Intervals](#intervals), [Testing](#testing) | Derive one MLE and one sample size by hand | Explain a p-value and an interval to a friend without a wrong sentence |
| 4 | [Which test](#which-test), [ANOVA](#anova), [Bayesian](#bayesian), [Several variables](#multivariate), [Regression](#regression), [Counts](#glm), [Time series](#time-series) | Rerun `ols.py` with a new confounder and predict the sign of the bias first | Say what breaks when each regression assumption fails |
| 5 | [A/B testing](#ab-testing), [Hard parts](#ab-advanced), [Bandits](#bandits), [Causal](#causal) | Design a test for a product you use, and write it on one page | Defend unit, metric, size, and what you would do if SRM fails |
| 6 | [ML](#ml-stats), [LLM](#llm-stats), [Simulation](#monte-carlo), [Scenarios](#scenarios), [Mocks](#mock) | One mock interview aloud each day | Finish a case in 15 minutes with a decision |

For quant roles, swap week 6's ML and LLM pages for [Processes](#processes), [Puzzles](#puzzles) and [Betting games](#quant-games). Do ten minutes of puzzles daily from week 1.

## Twelve-day track

| Day | Focus | Check |
|---|---|---|
| 1 | [How to answer](#answer-method), [Conditional](#conditional) | 5 Bayes questions in the drill |
| 2 | [Random variables](#random-variables) | HH, coupon collector and matching from memory |
| 3 | [Distributions](#distributions), [Limit theorems](#limit-theorems) | Six z-values, the Poisson zero trick |
| 4 | [Intervals](#intervals), [Testing](#testing) | Size a test aloud: $16\sigma^2/\delta^2$ |
| 5 | [Which test](#which-test), [Sampling](#sampling) | Simpson, Berkson, survivorship: one example each |
| 6 | [A/B testing](#ab-testing) | The nine steps from memory |
| 7 | [Hard parts](#ab-advanced) | CUPED and interference in one minute each |
| 8 | [Regression](#regression) | Assumptions and what breaks |
| 9 | [Causal](#causal) or [ML](#ml-stats) or [LLM](#llm-stats), by role | One "say it in the interview" aloud |
| 10 | [Scenarios](#scenarios) 1 to 6 | Each in 8 minutes, recorded |
| 11 | [Mocks](#mock), rest of scenarios | Score yourself with the table |
| 12 | [Formula sheet](#formula-sheet), drill missed questions | Sleep early |

## Three habits that compound

1. **Predict before you compute.** Write a guess first. The gap between guess and answer is where intuition grows.
2. **Simulate what surprises you.** Ten lines of NumPy settle any argument.
3. **Explain one idea a day in writing**, in five sentences for someone outside the field. If you cannot, you have found tomorrow's topic.

:::tip Make it yours
Keep a list of your own examples from work, such as an experiment that misled you, a metric you fixed, or an evaluation with too few cases. Interviewers remember a real story about a small sample much longer than a definition of standard error.
:::
