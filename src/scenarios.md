eb: Interviews · 1 of 5
title: Scenarios with full answers
lead: Twelve open cases of the kind senior interviews are built from. Each has the prompt, a full answer in the order you would say it, and the follow-ups that usually come next. Read the prompt, talk for five minutes, then compare.
meta: 12 cases
---
## How to practise a case

Use the structure from [How to answer out loud](#answer-method): goal, metric, design, analysis, stress-test, decision. Record yourself once. Most people find they never stated a decision.

## Case 1: "Daily orders dropped 8% yesterday. What happened?"

:::walk
1. **Is it real?** Compare with the same weekday over the last 8 weeks. If the usual spread is ±5%, 8% is notable. Check for logging gaps, late data, a dashboard change.
2. **How wide?** Split by platform, app version, city, new and returning users, payment method. A drop in *one* slice points to a cause. An equal drop everywhere points to something global: holiday, weather, competitor, pricing.
3. **Where in the funnel?** Orders = visitors × reach a menu × add to cart × pay. Find which factor moved.
4. **What changed?** Releases, experiments ramped up, campaigns ended, outages, partner issues. Match the *hour* the drop began.
5. **Size it and act.** Roll back if a release fits. Otherwise monitor with a stated threshold.
:::

```text Example: decomposing the drop
              Last week    Yesterday    Change
Visitors       1,000,000     990,000     -1%
Reach menu        60%          60%        0
Add to cart       30%          30%        0
Pay success       50%          46.5%     -7%     <- here
Orders            90,000      82,863     -7.9%

Then split payment success by method: UPI fell from 55% to 48%, cards unchanged.
Next step: ask the payments team about the UPI provider, starting at the hour it began.
```

**They will ask:** "What if every segment is stable but the total fell?" Then the mix shifted toward segments with lower conversion. Report mix and rate effects separately (Simpson's paradox).

## Case 2: "The test shows +1.5% conversion, p = 0.20. The PM wants to ship."

"First, the interval. Say it is −0.8% to +3.8%. So the data is consistent with a small loss and with a sizeable gain. That's not evidence of no effect, just not enough information. Second, was the test sized for 1.5%? If its MDE was 4%, we should have expected this. Third, the decision. If the change is free to maintain, reversible and guardrails look clean, shipping is a reasonable bet, but we should record it as 'neutral, shipped for strategic reasons' and not claim +1.5% in the quarterly review. If it adds complexity, I wouldn't ship. If it matters, I'd rerun with the right size, maybe with CUPED, and pool only if we planned to."

**They will ask:** "Can we just run it another week?" Extending because the result is nearly significant inflates false positives. A fresh test, or a sequential design chosen from the start, does not.

## Case 3: "Design a metric for the quality of a chat assistant."

1. **Goal.** Users get their task done, safely, and come back.
2. **Candidates.** Thumbs-up rate: direct, but few respond and they are not typical. Message count: ambiguous, since more messages may mean engagement or frustration. Task completion judged on a sample: closest to the goal, but costs money. Return within 7 days: a real outcome, but slow and noisy.
3. **Proposal.** Primary: share of sampled conversations in which the task was completed, scored by a model judge calibrated against human labels. Guardrails: harmful output rate, latency, cost per conversation. Long-term check: 28-day retention.
4. **Validate.** The metric must move the right way in past experiments with known outcomes, including a deliberately *degraded* version. It must also be stable in A/A tests.
5. **Weakness.** The judge can be gamed by style. Refresh the human labels monthly and track agreement.

**They will ask:** "How many conversations do you score?" For ±2 points around 80%: $1.96^2 \times 0.16/0.02^2 \approx 1{,}540$, sampled by user, not by message.

## Case 4: "We raised prices 10% in one country. Did revenue go up because of it?"

"We can't rewind, so I need a comparison for what would have happened. I'd use difference in differences or synthetic control, with countries that followed a similar path before. I'd plot at least 6 to 12 months of history to judge parallel trends, choose a window that avoids the days just before the change, since customers may have rushed to buy, and run placebo tests: pretend other countries, or an earlier date, had the change. If the real gap is not larger than most placebo gaps, I can't claim an effect. I'd also look at volume and churn: revenue may rise at first while customers on annual plans have not yet had the chance to leave."

**They will ask:** "Only one country was treated. What is your sample size?" In effect, one. Uncertainty comes from the spread of placebo effects across untreated countries, not from the number of customers.

## Case 5: "Our churn model has 0.92 AUC, but the retention campaign did not reduce churn."

"The model predicts *who will leave*. The campaign needs *who can be persuaded*. Those are different groups. Some will leave whatever we do, and some would have stayed anyway. Discounts to the second group cost money, and contacting people who had forgotten their subscription can even trigger cancellation. I'd randomise: among high-risk users, half get the offer. That gives the average effect. With that data I'd fit an uplift model that estimates the difference between treated and untreated outcomes, and target by uplift times value, minus cost. Before that, I'd check for leakage. An AUC of 0.92 for churn is high, and a feature like 'visited cancellation page' would explain it."

**They will ask:** "How do you evaluate an uplift model when you never see both outcomes?" Sort a randomised hold-out by predicted uplift and compare treated and untreated within each decile: a Qini or uplift curve.

## Case 6: "You are given 30 metrics. Four are significant. Summarise the test for executives."

"With 30 metrics and no real effects, I'd expect 1.5 false alarms at 5%. So four is more than chance suggests, but not all four are likely real. I'd lead with the one primary metric we chose in advance. For the others, I'd apply Benjamini-Hochberg and see how many survive. I'd check whether they tell a consistent story, since metrics that move together through a clear mechanism are more believable than four unrelated ones. To the executives: 'The primary metric rose 1.2%, between 0.4 and 2.0. Two related measures support that. We saw one possible concern in refunds, which we'll watch during rollout.' Two sentences, one decision, one risk."

## Case 7: "Estimate the number of fraudulent accounts."

:::walk
1. **Define fraud** in a way a reviewer can apply consistently.
2. **Do not count detections.** Those are what you already catch.
3. **Stratify** accounts by risk score: say high (1%), medium (9%), low (90%).
4. **Sample and review** 500 in each, blind to the score.
5. **Weight back** and give an interval.
:::

```text Example: the estimate, with 10 million accounts
Stratum   Accounts     Sample   Fraud found   Rate     Estimated fraud
High        100,000      500        300        60%          60,000
Medium      900,000      500         25         5%          45,000
Low       9,000,000      500          2         0.4%        36,000
                                              Total        141,000   (1.4%)

The interval is dominated by the LOW stratum: 2 in 500 could be 0.1% to 1.4%,
which is 10,000 to 130,000 accounts. Put the next 2,000 reviews there.
```

**They will ask:** "What if reviewers make mistakes?" Have two people review a subset, estimate the error rates, and correct as for an imperfect test. In the low stratum, even a 0.5% false positive rate by reviewers would swamp the true rate.

## Case 8: "How would you decide between two recommendation models?"

"Offline first: compare nDCG or recall on the same users, split by time, and bootstrap by user. Offline logs favour whatever the current model showed, so a tie or small loss isn't fatal. Then interleaving, which needs few users and tells me which ranking people prefer. Then an A/B test on the metric that matters: long-term engagement or purchases per user, with guardrails for diversity, creator exposure and latency. I'd check for feedback loops, because if both models train on pooled logs, each learns from the other's traffic. That is interference, so I'd separate training data by arm if the difference matters."

## Case 9: "Your survey says 70% would buy. Sales are 3%. Explain."

Stated intentions overstate action, because saying yes costs nothing. Check who was surveyed (fans, a non-random panel), how the question was worded, and whether price was shown. Use the *ranking* of options from a survey, more than the level. Calibrate with history: if 70% stated intent led to 4% purchase last time, use that ratio. Better, measure behaviour: a pre-order page, or a small-region launch. **Conjoint analysis** forces trade-offs between features and price, and gives more honest preferences than a direct question.

## Case 10: "How many support agents should we schedule?"

"Calls arrive roughly as a Poisson process whose rate changes by hour, so I'd forecast the rate per half hour, by weekday. Handling times are skewed, so I'd use their actual distribution. Offered load is rate times average handling time: 120 calls an hour at 6 minutes is 12 agents' worth of work. With exactly 12 the queue would grow without limit, because arrivals are random. The Erlang C formula, or a simulation, gives the number needed for a target like '80% answered within 20 seconds', which works out to 16 here (code below). I'd add a margin for forecast error, because uncertainty in the rate matters more than Poisson noise. And I'd check fit: if the variance of counts exceeds the mean, the simple model will understaff."

```python staffing.py
import numpy as np
from math import factorial, exp
def erlang_c(a, s):
    """Chance that a caller has to wait: offered load a, s agents."""
    top = a**s / factorial(s) * s / (s - a)
    return top / (sum(a**k / factorial(k) for k in range(s)) + top)
rate, handle = 120, 6 / 60                       # calls per hour, hours per call
a = rate * handle
for s in range(13, 18):
    pw = erlang_c(a, s); mu = 1 / handle
    within = 1 - pw * exp(-(s - a) * mu * 20 / 3600)
    print(f"{s} agents: busy {a/s:.0%}, chance to wait {pw:.0%}, answered within 20 s {within:.0%}, mean wait {3600*pw/((s-a)*mu):.0f} s")
```

## Case 11: "Sellers with a verified badge sell 40% more. Should we give everyone the badge?"

"That comparison mixes the badge's effect with who gets it. Verified sellers were probably larger and better to begin with. And even if the badge has a real effect, it might come from *standing out*. If everyone has it, the signal disappears. So there are two questions. For the causal effect of a badge today: use the approval rule, for example compare sellers just above and just below the threshold of 100 orders. For the effect of giving it to all: that needs a market-level test, such as whole categories or cities, because sellers compete for the same buyers and part of the 40% may be taken from neighbours."

The key phrase is **general equilibrium**: the effect of treating one is not the effect of treating all.

## Case 12: "You have one week to say whether a new drug-dosing alert works in our hospitals."

"In a week I can't measure the final outcome, which is adverse events. Those are rare. I can measure whether the alert fires correctly, whether clinicians change doses, and whether alert fatigue rises. For the effect on patients I'd propose a stepped rollout: hospitals switch on in random order over months. That's fair, practical, and gives a comparison at each step. The unit is the hospital, so I'd use mixed models or cluster-robust errors, with few-cluster corrections. I'd have a clinical safety review define stopping rules before we begin. In one week I'd deliver the evidence on process, the design and the sample size, and be explicit that effectiveness is not yet known."

Saying clearly what cannot be known in the time available is itself a strong answer.

## Practice

:::qa [Cases|2] A competitor's blog claims their redesign increased conversion by 85%, from a test with 1,200 visitors. Your boss wants to copy it. Respond.
An 85% lift is far outside what mature sites usually see, so apply Twyman's law. With 1,200 visitors at, say, 3% baseline, that is about 18 against 33 purchases, and the interval on the lift is enormous. A small test that reaches significance necessarily exaggerates, and only winners get published. Treat it as an idea, and test it ourselves with enough users for a realistic 3 to 5% lift.
:::

:::qa [Cases|3] Two data scientists analyse the same experiment and reach opposite conclusions. How do you resolve it?
Compare choices, not conclusions: population and filters, metric definition, outlier rule, unit of analysis, time window, one- or two-sided test. Find the first difference that flips the result. Usually it is the denominator or an outlier rule. Go back to the pre-written analysis plan. If there was none, show the results under all reasonable choices. If the sign depends on the choice, the honest conclusion is that the evidence is weak. Then write the plan first next time.
:::

:::keys Key takeaways
- Check that a surprising number is real before explaining it.
- Name what you would compare against. Without a comparison there is no effect.
- Separate "who will do it" from "who changes because of us".
- Finish with a recommendation, its uncertainty, and what would change your mind.
:::

## References

1. Kohavi, Deng and Vermeer. [A/B testing intuition busters](https://exp-platform.com/abtestingintuitionbusters/). KDD 2022. On implausible published lifts and the winner's curse.
2. Kastelman and Ramesh, DoorDash. [Switchback tests and randomized experimentation under network effects](https://careersatdoordash.com/?p=78). 2018. For marketplace cases such as 8 and 11.
