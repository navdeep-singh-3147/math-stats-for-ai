eb: Practice · 3 of 3
title: Glossary
lead: Each term in one or two plain sentences, with a link to the page that explains it properly.
meta: A to Z
---
| Term | Meaning |
|---|---|
| **A/A test** | An experiment in which both groups get the same product, used to check the machinery. [A/B testing](#ab-testing) |
| **ANOVA** | Tests whether several group averages differ by more than the noise inside the groups. [ANOVA](#anova) |
| **Arbitrage** | A profit without any risk, from prices that do not fit together. [Options](#options) |
| **AUC** | The chance that a random positive is scored above a random negative. [ML](#ml-stats) |
| **Autocorrelation** | How strongly a series relates to its own past. [Time series](#time-series) |
| **Backtest** | Trying a trading rule on past data. [Signals](#alpha-research) |
| **Bandit** | An algorithm that learns which option is best while already favouring it. [Bandits](#bandits) |
| **Base rate** | How common something is before you see any evidence. Same as the prior. [Conditional](#conditional) |
| **Benjamini-Hochberg** | A way to limit the share of false findings among many tests. [Testing](#testing) |
| **Berkson's paradox** | A false association created by looking only at a selected group. [Sampling](#sampling) |
| **Bias (estimator)** | How far the average estimate is from the truth. More data does not remove it. [Estimation](#estimation) |
| **Bootstrap** | Resampling your data with replacement to see how much a result would vary. [Intervals](#intervals) |
| **Calibration** | Events predicted at 70% happen about 70% of the time. [ML](#ml-stats) |
| **Censoring** | You know that something lasted at least this long, but not how long. [Time series](#time-series) |
| **Central limit theorem** | Averages of many independent values are roughly normal. [Limit theorems](#limit-theorems) |
| **Collider** | A variable caused by two others. Conditioning on it makes them look related. [Causal](#causal) |
| **Confidence interval** | A range from a method that captures the truth in, say, 95% of repeated studies. [Intervals](#intervals) |
| **Confounder** | Something that affects both the treatment and the outcome. [Causal](#causal) |
| **Conjugate prior** | A prior that keeps its family after updating, so the maths is simple. [Bayesian](#bayesian) |
| **Covariance matrix** | A table of how every pair of variables moves together. [Several variables](#multivariate) |
| **CUPED** | Using data from before a test to remove noise. [Hard parts](#ab-advanced) |
| **Degrees of freedom** | How many values can still vary once you have estimated something. [Estimation](#estimation) |
| **Delta method** | Approximates the error of a function of an average by a straight line. [Limit theorems](#limit-theorems) |
| **Design effect** | How much clustering inflates the variance. [Hard parts](#ab-advanced) |
| **Expected value** | The long-run average. [Random variables](#random-variables) |
| **Fisher information** | How sharply the data identifies a parameter. [Estimation](#estimation) |
| **GLM** | Regression adapted to counts, yes/no outcomes and positive amounts. [Counts](#glm) |
| **Guardrail metric** | One that must not get worse, even if the primary improves. [A/B testing](#ab-testing) |
| **Hazard** | The chance of the event now, given that it has not happened yet. [Time series](#time-series) |
| **Heteroscedasticity** | The spread of errors differs across the data. [Regression](#regression) |
| **ICC** | The share of variance that lies between clusters. [Hard parts](#ab-advanced) |
| **Indicator variable** | 1 if something happens, 0 if not. Its average is a probability. [Random variables](#random-variables) |
| **Instrument** | Something that shifts the treatment and affects the outcome in no other way. [Causal](#causal) |
| **Interaction** | The effect of one change depends on another. [ANOVA](#anova) |
| **Information coefficient** | The correlation between a signal and the return that followed. [Signals](#alpha-research) |
| **Intention to treat** | Comparing people by what they were assigned, not by what they did. [Hard parts](#ab-advanced) |
| **KL divergence** | The extra cost of believing one distribution when another is true. [ML](#ml-stats) |
| **Likelihood** | How well a parameter value explains the data you saw. [Estimation](#estimation) |
| **Likelihood ratio** | How many times more probable the evidence is under one hypothesis than another. [Conditional](#conditional) |
| **MAP** | The most probable parameter after combining prior and data. [Estimation](#estimation) |
| **Markov chain** | A process whose next step depends only on the present state. [Processes](#processes) |
| **Martingale** | A fair game: the expected next value is the current value. [Processes](#processes) |
| **MDE** | The smallest effect a test is designed to detect. [Testing](#testing) |
| **Mediator** | A step on the path from cause to effect. [Causal](#causal) |
| **MLE** | The parameter that makes the observed data most probable. [Estimation](#estimation) |
| **Multicollinearity** | Predictors that overlap, making their separate effects unstable. [Regression](#regression) |
| **Null hypothesis** | The "nothing is going on" explanation you test against. [Testing](#testing) |
| **Nash equilibrium** | A pair of strategies that neither player wants to change alone. [Game theory](#game-theory) |
| **Offset** | An adjustment that turns a model of counts into a model of rates. [Counts](#glm) |
| **Overdispersion** | Counts vary more than a Poisson allows. [Distributions](#distributions) |
| **p-value** | If nothing were going on, how often you would see a result at least this extreme. [Testing](#testing) |
| **Option** | The right, but not the duty, to buy or sell at a fixed price. [Options](#options) |
| **PCA** | Replaces many columns with a few that keep most of the variation. [Several variables](#multivariate) |
| **Permutation test** | Shuffling the labels to see what chance alone produces. [Which test](#which-test) |
| **Posterior** | Your belief about a parameter after seeing the data. [Bayesian](#bayesian) |
| **Power** | The chance of detecting an effect that is really there. [Testing](#testing) |
| **Propensity score** | The chance of being treated, given what is known about a person. [Causal](#causal) |
| **PSI** | A measure of how far a distribution has moved. [ML](#ml-stats) |
| **Regret** | The reward lost by not always choosing the best option. [Bandits](#bandits) |
| **Regression to the mean** | Extreme results tend to be followed by more ordinary ones. [Joint](#joint) |
| **Sample ratio mismatch** | The split of users differs from the one you set. A sign of a broken test. [A/B testing](#ab-testing) |
| **Sharpe ratio** | Average return divided by its standard deviation, per year. [Signals](#alpha-research) |
| **Shrinkage** | Pulling noisy estimates toward a common value. [Bayesian](#bayesian) |
| **Simpson's paradox** | A trend that reverses when groups are combined. [Sampling](#sampling) |
| **Standard error** | How much an estimate would vary between repeated samples. [Limit theorems](#limit-theorems) |
| **Stationary** | A series whose behaviour does not change over time. Also, the long-run distribution of a Markov chain. [Time series](#time-series) |
| **SUTVA** | The assumption that one person's treatment does not affect another's outcome. [Hard parts](#ab-advanced) |
| **Switchback** | An experiment that alternates versions across time slots in a region. [Hard parts](#ab-advanced) |
| **Type I, Type II error** | A false alarm; a miss. [Testing](#testing) |
| **Winner's curse** | The best of many noisy results is probably overestimated. [Joint](#joint) |
