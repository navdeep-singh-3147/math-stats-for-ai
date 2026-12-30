eb: Interviews · 2 of 5
title: Mock interviews
lead: Four complete interviews with the follow-ups that raise the level. Cover the candidate's lines and answer first. The notes after each explain what the interviewer was scoring.
meta: 4 interviews
---
## Interview 1: product data scientist, 25 minutes

**Topic: probability inside a product story, then an experiment.**

:::dlg
**Interviewer:** A user sees 5 posts per session. Each post is an ad with probability 0.1, independently. What is the chance of seeing at least one ad?

**Candidate:** "At least one" suggests the complement. No ads in 5 posts is $0.9^5 = 0.59$, so the answer is about 41%.

**Interviewer:** The team proposes instead that exactly one of every 10 slots is an ad, at a random place. For a user who sees 10 posts, compare the two.

**Candidate:** Both give 1 ad on average. In the first, the count is binomial with variance $10 \times 0.1 \times 0.9 = 0.9$, and 35% of users see none. In the second everybody sees exactly one, so the variance is zero. The second gives a more consistent experience, and steadier revenue per session.

**Interviewer:** Which would you prefer for the business?

**Candidate:** I'd lean to the second. Total ads are equal, but the first sometimes shows three or more to the same person: that is about 7% of users. If annoyance grows faster than the number of ads, the uneven version does more harm. The risk is predictability, since people learn to skip a fixed pattern, so I'd keep the position random.

**Interviewer:** How would you test it?

**Candidate:** Randomise by user. Primary metric: ad revenue per user, with time spent and 28-day retention as guardrails. I expect the difference in revenue to be small, so what I really want is to show retention isn't worse. That's a non-inferiority question. I'd agree a margin with the team, say 0.3 points, and size the test for that.

**Interviewer:** The test finishes. Revenue +0.5%, not significant. Time spent +0.8%, p = 0.01. What now?

**Candidate:** First I'd check the sample ratio. Then: revenue didn't fall in a way we can detect, and time spent improved, which fits the mechanism. Time spent was a guardrail, so I'd treat the gain as supporting evidence and not the headline. If the retention interval stays above our margin, I'd ship, and keep a small holdback, because ad fatigue takes longer than two weeks to appear.
:::

:::note What was scored
**The complement, immediately.** **Comparing variance and not only the mean:** this is what separates a good answer from a complete one. **Reframing to non-inferiority** when the goal was "do no harm". **A decision at the end**, with a follow-up plan. A weaker candidate would have said "not significant, so no effect".
:::

Check the 7%: $P(X \ge 3) = 1 - 0.349 - 0.387 - 0.194 = 0.070$.

## Interview 2: ML engineer, 25 minutes

**Topic: likelihood, regularisation and evaluation.**

:::dlg
**Interviewer:** Why do we use cross-entropy for classification, and not squared error?

**Candidate:** Two reasons. Statistically, cross-entropy is the negative log-likelihood of a Bernoulli or categorical outcome, so minimising it is maximum likelihood. Practically, with a sigmoid output the gradient of cross-entropy is simply prediction minus label. With squared error there's an extra factor $p(1-p)$, which goes to zero when the model is confidently wrong, so learning stalls exactly where it should be fastest. Also, cross-entropy with a logistic model is convex, and squared error isn't.

**Interviewer:** Is squared error on probabilities ever sensible?

**Candidate:** Yes, as an evaluation metric. That's the Brier score. It's also a proper scoring rule, meaning that honest probabilities minimise it. It's bounded, so one confident mistake doesn't dominate as it does in log loss.

**Interviewer:** You add L2 regularisation and validation loss improves. Explain it statistically.

**Candidate:** It's a normal prior on the weights, centred at zero, so I'm now doing MAP estimation. It adds bias, since weights are pulled toward zero, and reduces variance across training samples. Validation improved, so the variance saved was worth more than the bias added. That suggests I was overfitting, and more data would probably have helped too.

**Interviewer:** Your model gets 92.0% on a test set of 2,000, and the old one 91.2%. Is it better?

**Candidate:** The standard error of each is about 0.6 points, so as separate numbers they're indistinguishable. But they ran on the same 2,000 examples, so I'd look at the disagreements. The net difference is 16 examples. If they disagreed on 40, that's 28 against 12, and an exact test gives p of about 0.02. If they disagreed on 300, it's 158 against 142, which is noise.

**Interviewer:** Nice. And how many times have you used this test set?

**Candidate:** That's the right question. If I chose among 50 variants on it, the best score is optimistic. I'd want a fresh sample before claiming anything.
:::

:::note What was scored
**Giving both a statistical and a practical reason.** **Knowing the gradient argument.** **Moving from separate error bars to a paired comparison without being prompted**, and stating what extra number is needed. **Admitting test-set reuse** when challenged, without getting defensive.
:::

## Interview 3: quant researcher, 25 minutes

**Topic: expected value, conditioning and regression.**

:::dlg
**Interviewer:** I roll a die. You may take the value in rupees, or pay ₹1 to roll again, as often as you like. How much is the game worth?

**Candidate:** Let $V$ be the value of the game before a roll. After seeing $x$, I take $x$, or continue for $V - 1$. So $V = E[\max(x, V-1)]$. Suppose I stop at 4 or more. Then $V = \frac{4+5+6}{6} + \frac12(V-1)$, so $\frac12 V = 2.5 - 0.5 = 2$ and $V = 4$. Check: the continuation value is 3, so at a 3 I'm indifferent, and 4 and above is right to stop. The game is worth ₹4.

**Interviewer:** Good. Now I roll two dice and tell you the sum is at least 10. What is the expected value of the larger die?

**Candidate:** Outcomes with sum at least 10: (4,6), (6,4), (5,5), (5,6), (6,5), (6,6). Six equally likely outcomes. The larger is 6 in five of them and 5 in one. So $35/6 = 5.83$.

**Interviewer:** You regress stock returns on a signal and get a t-statistic of 2.5. Do you trade it?

**Candidate:** Not from that alone. How many signals did I try? With 100 useless ones, I'd expect one or two above 2.5 by luck. Then: are the errors independent? Overlapping multi-day returns create autocorrelation, and stocks on the same day move together, so I'd cluster by date or use Newey-West. That often cuts a t-stat a good deal. Was the signal available at that time? Does it hold in a later period I haven't touched? And is the edge larger than trading costs?

**Interviewer:** Suppose the $R^2$ is 0.2%. Isn't that useless?

**Candidate:** No. For daily returns that's a correlation of about 4.5% between forecast and outcome. By the rule of thumb that the information ratio is about the correlation times the square root of the number of independent bets, 0.045 over 5,000 independent bets a year gives about 3, which would be excellent. The catch is 'independent': real bets are correlated, so the effective number is much smaller.
:::

:::note What was scored
**Writing the recursion and then checking the stopping rule against it.** **Listing the outcomes** quickly when the space is small. **Raising multiple testing first** when shown a t-statistic. **Knowing that low $R^2$ is normal in returns**, and explaining why breadth matters.
:::

## Interview 4: applied AI engineer, 25 minutes

**Topic: evaluating an LLM agent.**

:::dlg
**Interviewer:** Your customer support agent resolves 82% of 100 test conversations. Your manager wants to announce 82%. Comments?

**Candidate:** With 100 cases the interval is about 73% to 88%. I'd also ask where the cases came from. If we wrote them ourselves, they're likely easier than real traffic. And who decided 'resolved'? If a model judge did, I'd want its agreement with people. So I'd say 'about 80% on our test set, give or take 8 points', and I'd start a sample from production.

**Interviewer:** The judge agrees with humans 88% of the time. Good enough?

**Candidate:** Depends on the base rate. If humans pass 82%, always answering 'pass' already gives 82% agreement. I'd compute kappa. And I'd look at the two error types separately. Say it passes 97% of truly resolved cases but also 53% of unresolved ones. That still gives 88% agreement and hides half of our failures.

**Interviewer:** So what do you do with such a judge?

**Candidate:** Fix the rubric first: one criterion per call, with examples of failures it missed. Until then I can correct the average using its error rates, but the correction is noisy when the judge is weak. For comparing two versions the bias partly cancels, unless one version is more fluent at sounding resolved.

**Interviewer:** The agent has six steps, each 96% reliable. Management wants 95% end to end.

**Candidate:** $0.96^6 = 78\%$, if steps fail independently. To reach 95% with six steps, each needs $0.95^{1/6} = 99.1\%$. I'd measure where failures actually cluster, since it's rarely even. Then add verification and one retry on the worst steps, or merge steps. If a check catches 90% of failures, a 96% step becomes about 99.5% after one retry, and six of those give 97%.

**Interviewer:** And how would you prove that it worked?

**Candidate:** Same tasks, both versions, several runs per task because the agent is random, and a paired comparison clustered by task. Going from 78% to about 95% is large, so 100 tasks would be enough to see it. For the last few points I'd need several hundred.
:::

:::note What was scored
**An interval without being asked.** **Comparing agreement with the base rate.** **Doing $p^k$ in both directions.** **Matching sample size to effect size.** The strongest moment was "hides half of our failures": turning a statistic into its consequence.
:::

Check the judge figures: $0.82 \times 0.97 + 0.18 \times 0.47 = 0.88$. And $0.96 + 0.04 \times 0.9 \times 0.96 = 0.9946$, with $0.9946^6 = 0.968$.

## Score yourself

| Dimension | Weak | Strong |
|---|---|---|
| Set-up | Starts calculating at once | Restates the problem and names assumptions |
| Correctness | Right formula, wrong condition | Knows when it fails |
| Communication | Silent, then a number | Thinks aloud, in order |
| Judgement | "It depends" | A recommendation with its risk |
| Follow-ups | Defends the first answer | Updates quickly when shown a problem |

:::tip Practise with a partner
Give them only the interviewer's lines, and ask them to add one "why?" after each answer. If you are alone, use [Drill mode](#drill) with the timer: 90 seconds for level 1, three minutes for level 2, and five for level 3.
:::

## References

1. Glassdoor. [Meta data science interview reports](https://static.glassdoor.com.br/Interview/Meta-Data-Science-Interview-Questions-EI_IE40772.0,4_KO5,17_IP4.htm). Candidate reports of a statistics round and a product case round, which shaped the first interview. The dialogues themselves are written for this site.
2. Jane Street. [Probability and markets](https://www.janestreet.com/probability-markets/). The kind of reasoning rehearsed in the third interview.
