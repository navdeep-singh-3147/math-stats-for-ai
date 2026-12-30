eb: Interviews · 4 of 5
title: Question bank
lead: Every practice question on this site in one place, plus more that appear only here. Filter by topic and level, answer aloud, then open the answer. Level 1 is a phone screen, level 2 an onsite, level 3 a senior or quant round.
meta: Filter by topic, level or words
---
:::sim bankUI | Find questions | filters apply to the whole list below
:::

## Questions

:::qa [Counting|1] A password has 8 characters from 62 letters and digits. How many are there? How long would guessing take at a billion a second?
$62^8 \approx 2.18 \times 10^{14}$. At $10^9$ per second that is about 218,000 seconds, or 2.5 days for all, and half of that on average. Each extra character multiplies the time by 62.
:::

:::qa [Counting|2] In how many ways can you climb 10 stairs taking 1 or 2 at a time?
89. The last step comes from stair $n-1$ or $n-2$, so $f(n) = f(n-1) + f(n-2)$ with $f(1) = 1$, $f(2) = 2$: the Fibonacci numbers. Recognising the recursion matters more than the number.
:::

:::qa [Counting|2] A committee of 4 is chosen from 6 engineers and 5 designers. What is the chance it includes at least one of each?
Total $\binom{11}{4} = 330$. All engineers: $\binom64 = 15$. All designers: $\binom54 = 5$. So $1 - 20/330 = 93.9\%$.
:::

:::qa [Counting|3] A random walk of 10 fair steps ends where it started. What is the chance it never went below its start?
1/6. This is the ballot problem. Paths that return to 0 after $2n$ steps number $\binom{2n}{n}$, and those never going below are the Catalan number $\frac{1}{n+1}\binom{2n}{n}$. The ratio is $\frac{1}{n+1} = \frac16$ for $n = 5$.
:::

:::qa [Bayes|1] 60% of users are on Android and 40% on iOS. The crash rate is 2% on Android and 1% on iOS. A session crashed. What is the chance it was Android?
Weights: $0.6 \times 0.02 = 0.012$ against $0.4 \times 0.01 = 0.004$. So $0.012/0.016 = 75\%$.
:::

:::qa [Bayes|2] You search for a lost phone. It is equally likely to be in any of 4 rooms. You search the first room, where you would have found it 80% of the time if it were there, and find nothing. What is the chance it is in that room?
$\frac{0.25 \times 0.2}{0.25 \times 0.2 + 0.75} = \frac{0.05}{0.80} = 6.25\%$. The others rise to 31.25% each. A failed search is evidence, and its strength depends on how thorough it was.
:::

:::qa [Bayes|3] A lie detector is right 90% of the time for both truth and lies. Of 1,000 employees, 10 stole. All are tested. How many of those who fail are innocent, and what second test would you need to be 90% sure?
Fail: 9 thieves and 99 innocents, so 92% of those who fail are innocent. Odds are 9 : 99, or 1 : 11. To reach 9 : 1 you need a likelihood ratio of 99, which means a second independent test that is, for example, 99% accurate both ways.
:::

:::qa [Expectation|1] You play a game that costs ₹10. You roll two dice and win ₹50 for a double six and ₹20 for any other double. Should you play?
$\frac{1}{36}(50) + \frac{5}{36}(20) = \frac{150}{36} = 4.17$. You lose ₹5.83 a game on average. Do not play.
:::

:::qa [Expectation|2] A class of 20 students each pick a random number from 1 to 100. How many pairs do you expect to match?
$\binom{20}{2}/100 = 1.9$. Linearity over pairs. The chance of at least one match is about $1 - e^{-1.9} = 85\%$.
:::

:::qa [Expectation|2] $X$ is normal with mean 0. What is the correlation between $X$ and $X^2$? Are they independent?
Zero: $E[X \cdot X^2] = E[X^3] = 0$ by symmetry. They are clearly dependent, because $X$ determines $X^2$. Correlation only sees straight lines.
:::

:::qa [Expectation|2] What is the expected number of tosses to see both a head and a tail?
3. The first toss gives one side. Then you wait for the other, which takes 2 tosses on average. It is the coupon collector with two coupons.
:::

:::qa [Expectation|3] An elevator with 10 people serves 10 floors. Each person picks a floor at random. How many stops do you expect?
$10\left(1 - 0.9^{10}\right) = 6.51$. One indicator per floor. The variance is smaller than for independent floors, because the indicators are negatively correlated.
:::

:::qa [Distributions|1] What is the memoryless property, and which distributions have it?
$P(T > s+t \mid T > s) = P(T > t)$: the time already waited tells you nothing. Only the geometric (discrete) and the exponential (continuous) have it.
:::

:::qa [Distributions|1] What is the difference between a PDF and a PMF? Can a PDF be above 1?
A PMF gives probabilities of separate values. A PDF gives density, and probability is the area under it. Yes: uniform on 0 to 0.5 has density 2 everywhere, and area 1.
:::

:::qa [Distributions|2] A call centre receives 120 calls per hour. What is the chance of more than 3 calls in a minute?
The rate is 2 a minute. $1 - e^{-2}\left(1 + 2 + 2 + \frac{8}{6}\right) = 1 - 0.857 = 14.3\%$.
:::

:::qa [Distributions|2] Why does multiplying many random growth factors give a lognormal?
The log of a product is a sum of logs. By the central limit theorem that sum is roughly normal, so the product is roughly lognormal. It explains the right-skewed shape of prices, incomes and city sizes after a period of proportional growth.
:::

:::qa [Distributions|3] The sum of two independent exponentials with the same rate has what distribution? And the ratio $X/(X+Y)$?
The sum is Gamma$(2, \lambda)$, with density $\lambda^2 t e^{-\lambda t}$. The ratio is uniform on 0 to 1, and independent of the sum. This matches the fact that, given two arrivals by time $t$, the first is uniformly placed.
:::

:::qa [Joint|2] Three people each arrive at a random time in an hour. What is the expected time between the first and last arrival?
The expected minimum is 1/4 hour and maximum 3/4, so 30 minutes.
:::

:::qa [Joint|2] A bus of 40 has an average of 2 late passengers. Trips with bad weather (20% of them) average 6. What is the average on good days?
By the tower rule: $2 = 0.2 \times 6 + 0.8x$, so $x = 1$.
:::

:::qa [Joint|3] Two points are placed at random on a line of length 1. What is the expected distance between them, and its variance?
Mean $1/3$. $E[D^2] = 2 \times \mathrm{Var}(U) = 1/6$, so the variance is $1/6 - 1/9 = 1/18$.
:::

:::qa [Limit theorems|1] What is the law of large numbers? How is it different from the central limit theorem?
The law of large numbers says the sample average *approaches* the true mean. The central limit theorem says how it is *spread* around it: roughly normal with standard deviation $\sigma/\sqrt n$. The first gives the destination, and the second the error bars on the way.
:::

:::qa [Limit theorems|2] A casino game loses the player 1% of each ₹100 bet, with a standard deviation of ₹100. What is the chance a player is ahead after 100 bets? After 10,000?
After 100: mean −₹100, standard deviation ₹1,000, so $P(Z > 0.1) = 46\%$. After 10,000: mean −₹10,000, standard deviation ₹10,000, so $P(Z > 1) = 16\%$. The mean grows like $n$ and the spread like $\sqrt n$, so in the end the edge wins.
:::

:::qa [Limit theorems|3] Without knowing the distribution, bound the chance that a value is more than 3 standard deviations from its mean. How does this compare with the normal?
Chebyshev gives at most $1/9 = 11.1\%$. The normal gives 0.27%. The bound holds for every distribution with finite variance, and some distribution attains it, so it cannot be improved without more assumptions.
:::

:::qa [Processes|2] In a fair random walk starting at 0, what is the chance of reaching +3 before −2? How long does it take on average?
$2/(2+3) = 2/5$, and $2 \times 3 = 6$ steps.
:::

:::qa [Processes|2] Requests arrive at 80 per second at one server that handles 100 per second. What is the average time in the system? What if traffic grows by 12.5%?
For an M/M/1 queue: $1/(100-80) = 50$ ms. At 90 per second: $1/(100 - 90) = 100$ ms. A 12.5% rise in traffic doubles latency.
:::

:::qa [Processes|3] For Brownian motion, what is the probability that $W_1 > 0$ and $W_2 > 0$?
The correlation is $\mathrm{Cov}/\sqrt{1 \cdot 2} = 1/\sqrt2$. For jointly normal variables with mean zero, $P(\text{both} > 0) = \frac14 + \frac{\arcsin\rho}{2\pi} = \frac14 + \frac{\pi/4}{2\pi} = \frac38$.
:::

:::qa [Puzzles|2] A bag has 20 blue and 13 red balls. You repeatedly take out two. If they match, you put back a blue one. If they differ, you put back a red one. What colour is the last ball?
Red. Watch the number of reds: a red pair removes two reds, a mixed pair takes one red and returns it, and a blue pair leaves the reds alone. So the parity of red never changes. It starts odd and ends odd, so the last ball is red. Look for what stays constant.
:::

:::qa [Puzzles|2] You have two ropes. Each takes exactly an hour to burn, but unevenly. Measure 45 minutes.
Light rope A at both ends and rope B at one end. A is gone after 30 minutes. Then light B's other end: its remaining 30 minutes burn in 15. Total: 45 minutes.
:::

:::qa [Puzzles|3] 1,000 bottles, one poisoned. You have 10 testers and time for one round. Find the poisoned bottle.
Number the bottles in binary, 0 to 999. Tester $i$ takes a sip from every bottle whose $i$-th bit is 1. The pattern of who falls ill spells the bottle number. Ten yes/no results distinguish $2^{10} = 1024$ cases, which is why 10 is enough.
:::

:::qa [Sampling|1] What is the difference between a population and a sample? Between a parameter and a statistic?
The population is everyone you want to know about, and the sample is those you measured. A parameter (such as $\mu$) is a fixed fact about the population. A statistic (such as $\bar x$) is computed from the sample, and changes from sample to sample.
:::

:::qa [Sampling|1] When is the median better than the mean?
When you want the typical case and the data is skewed or has outliers: salaries, house prices, session length. When you need totals, use the mean, since mean times count is the total. A median cannot tell you revenue.
:::

:::qa [Sampling|2] Your mean is higher than your median. What can you say?
Usually the distribution has a longer right tail. It is not a strict rule: some skewed discrete distributions break it. Plot the data before drawing conclusions.
:::

:::qa [Sampling|3] You merge two datasets with standard deviations 5 and 5. Can the combined standard deviation be 50?
Yes, if the means are far apart. Total variance is the average within-group variance plus the variance between group means. With equal sizes and means 100 apart: $25 + 50^2 = 2525$, so a standard deviation of 50.2.
:::

:::qa [Estimation|1] Explain bias and variance of an estimator with a target analogy.
Bias is where the shots centre relative to the bullseye. Variance is how widely they scatter. A tight cluster in the wrong place has low variance and high bias. Mean squared error adds the bias squared to the variance.
:::

:::qa [Estimation|2] You observe 3 heads in 10 flips. What are the MLE and the MAP with a Beta(5, 5) prior?
MLE: $0.3$. MAP is the mode of Beta(8, 12): $\frac{8-1}{20-2} = 0.389$. The posterior mean is $8/20 = 0.4$. The prior acts like 10 extra flips centred on fairness.
:::

:::qa [Estimation|3] Two proofreaders read the same document. One finds 30 errors, the other 24, and 18 are the same. How many errors are still unfound?
Capture-recapture: total $\approx 30 \times 24/18 = 40$. Found so far: $30 + 24 - 18 = 36$, so about 4 remain. Assumes they work independently and errors are equally easy to find.
:::

:::qa [Intervals|2] The margin of error in a poll is ±3 points. What is the margin for the *lead* of one candidate over another?
About twice as large, close to ±6. The two shares are negatively correlated: a point gained by one is often lost by the other. $\mathrm{Var}(p_1 - p_2) = \frac{p_1 + p_2 - (p_1 - p_2)^2}{n}$, which is about $1/n$ in a two-way race, four times $\frac{0.25}{n}$.
:::

:::qa [Intervals|3] How do you get an interval for a relative lift, $\bar x_B/\bar x_A - 1$?
Three options. Delta method: the variance of the log ratio is $\frac{SE_A^2}{\bar x_A^2} + \frac{SE_B^2}{\bar x_B^2}$, so build the interval on the log scale and exponentiate. Fieller's method, which is exact for normal means. Or bootstrap both arms. Dividing the absolute interval by $\bar x_A$ ignores the noise in the baseline, which is acceptable only when the baseline is precise.
:::

:::qa [Testing|1] What is statistical power, and what raises it?
The chance of detecting an effect that really exists. It rises with a larger effect, more data, less noise, a larger $\alpha$, or a one-sided test. In practice you control sample size and noise: better metrics, CUPED, paired designs.
:::

:::qa [Testing|1] Interpret: "the difference was statistically significant but not practically significant".
The data rules out exactly zero, but the plausible effect is too small to matter. With 50 million users, a 0.01% change can have $p < 0.001$ and be worth less than the engineer's time to maintain it.
:::

:::qa [Testing|2] Should you use a 5% significance level for every test?
No. It is a convention. Set it from costs: a stricter level for irreversible or risky changes, and a looser one for cheap reversible ones. In physics, discoveries need 5 sigma. For a screening step before a confirming test, 10% or 20% may be sensible.
:::

:::qa [Testing|3] You run a test at 80% power and get p = 0.04. What is the chance that an identical repeat is also significant?
If the true effect equals the estimate ($z = 2.05$), the repeat has $P(Z > 1.96 - 2.05) = 54\%$. The observed effect is probably an overestimate, because you noticed it for being significant, so the real chance is lower. A single p-value just under 0.05 is weak evidence.
:::

:::qa [Choosing tests|1] What is the difference between a one-sample, two-sample and paired t-test?
One-sample compares a mean with a fixed number. Two-sample compares the means of two separate groups. Paired compares two measurements on the same units, by running a one-sample test on the differences.
:::

:::qa [Choosing tests|2] You compare average scores in five regions. Why ANOVA and not ten t-tests?
Ten tests at 5% give up to a 40% chance of a false alarm if independent (they are not quite, as they share groups). ANOVA asks once: is the variation *between* regions larger than expected from the variation *within* them? If yes, follow with Tukey's test to find which pairs differ.
:::

:::qa [Bayesian|2] What is the difference between a credible interval and a confidence interval?
A 95% credible interval contains the parameter with 95% probability, given the model and the prior. A 95% confidence interval comes from a procedure that covers the truth in 95% of repeated studies. With plenty of data and a weak prior they are nearly the same numbers.
:::

:::qa [Bayesian|2] Why might you use Thompson sampling instead of always showing the current best option?
Always showing the best so far (greedy) can lock on to a lucky early winner and never learn that another is better. Thompson sampling shows each option in proportion to the probability that it is the best, so uncertain options still get tried, and exploration fades as evidence grows.
:::

:::qa [Regression|1] What is the difference between correlation and regression slope?
Correlation has no units, runs from −1 to 1, and is symmetric. The slope has units, "orders per rupee", and depends on which variable is the outcome. They are linked by $\hat\beta = r\,s_y/s_x$. A strong correlation can have a tiny slope, and the other way round.
:::

:::qa [Regression|2] The residual plot is shaped like a funnel. What does it mean and what do you do?
The variance grows with the fitted value. Coefficients are still unbiased, but the usual standard errors are wrong. Use robust standard errors, or model the log of the outcome, or use weighted least squares if you know how the variance changes.
:::

:::qa [Regression|2] Interpret an interaction: sales = 50 + 3·ads + 20·festive + 2·(ads × festive).
Outside festivals each unit of ads goes with 3 more sales. During festivals it goes with 5. The 20 is the festival effect *when ads are zero*, which may be outside the data. Centre the ads variable to make that term meaningful.
:::

:::qa [Regression|3] A treatment dummy has a coefficient of 0.7 in a logistic model. You add a strong predictor that is unrelated to treatment, and the coefficient becomes 0.9. Is that confounding?
Not necessarily. Odds ratios are **non-collapsible**: adding any strong predictor of the outcome moves the coefficient away from zero, even when it is independent of treatment. To compare models, use average marginal effects on the probability scale.
:::

:::qa [Time series|2] What do the autocorrelation and partial autocorrelation functions tell you?
ACF is the correlation with each past lag, including indirect effects passed through the lags between. PACF removes the indirect part. An AR($p$) shows PACF cutting off after lag $p$ and ACF fading. An MA($q$) shows the reverse.
:::

:::qa [A/B testing|1] What is an A/A test and why run one?
Both groups get the same product. It checks the plumbing: the split, the logging, and the variance estimate. Over many A/A tests about 5% should be significant at the 5% level. If far more are, something is wrong, often the unit of analysis.
:::

:::qa [A/B testing|2] When should you not run an A/B test?
When there is too little traffic to detect anything useful, when the outcome takes years, when withholding is unethical or illegal, when the change is a legal requirement or a bug fix, when users interact so strongly that the arms mix, or when you would launch whatever the result.
:::

:::qa [A/B advanced|3] After launch, the metric gain was half of what the test showed. Why?
The winner's curse is the first suspect: you launched *because* the estimate was high. Others: novelty wearing off, a test population that differed from everyone (only active users in two weeks), interactions with later launches, or interference that flattered the test. Shrink test estimates toward your historical average, and use a holdback to measure the real effect.
:::

:::qa [Causal|2] What is a confounder? Give a product example and a way to handle it.
A variable that affects both the treatment and the outcome. Users who turn on notifications retain better, but keen users turn them on. Handle it by randomising the prompt, or, with observational data, by comparing users with the same prior activity, while admitting that motivation is not fully captured.
:::

:::qa [ML statistics|1] Precision or recall for cancer screening? For recommending videos?
Screening: recall, because a missed case is very costly and positives get a second test. Video: precision at the top few, because a miss is invisible and a bad suggestion is annoying. Always tie the choice to the cost of each error.
:::

:::qa [ML statistics|2] Why is the F1 score a harmonic mean?
A harmonic mean is pulled toward the smaller value, so you cannot get a high F1 with one of precision or recall near zero. With precision 1.0 and recall 0.01, the ordinary mean is 0.505, while F1 is 0.02. It gives equal weight to both, which rarely matches real costs, so $F_\beta$ or a cost-based threshold is often better.
:::

:::qa [LLM statistics|2] Two judges disagree on 20% of answers. How do you decide what the ground truth is?
First compute kappa, then read the disagreements. Many come from an unclear rubric, not from careless judges. Clarify it and re-label. For the rest, use a third judge or discussion on a sample. Keep the unresolved rate as an upper limit: no model can agree with people more than people agree with each other.
:::

:::qa [Simulation|2] How would you shuffle a dataset that does not fit in memory?
Assign each row a random key and sort by it with an external sort. Or in two passes: send each row to one of $m$ random buckets that each fit in memory, then shuffle within each bucket and concatenate. Both give a uniform shuffle. A streaming shuffle buffer is only approximately random.
:::

:::qa [Cases|2] Average session time went up 15% after a release. Is that good?
Not by itself. Perhaps people enjoy it more, or cannot find what they need, or the app became slower. Look at tasks completed per session, sessions per user, and retention. If time went up and completion went down, the release made things harder. Also check whether the definition of a session changed.
:::

:::qa [Cases|3] An executive asks: "How confident are you?" What do you answer?
Translate, do not recite. "I'm very confident it isn't harmful, and fairly confident that it helps by between half a percent and two percent. The biggest risk is not the statistics. It's that the test ran in a festive month. If that worries you, I'd hold back 10% through January." It covers the range, the main risk outside the numbers, and an action.
:::
