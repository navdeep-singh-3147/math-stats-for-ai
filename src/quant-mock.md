eb: Trading firms · 12 of 12
title: Mock interviews for trading firms
lead: Three complete interviews written out: a trader round, a researcher round and a fit round. Cover the candidate's part, answer aloud, and compare. The comments show what was scored.
meta: 3 mock interviews | Score sheet
---
## How to use these

Read only the interviewer's lines first. Answer each one aloud before you look. Record yourself once: the silences are longer than you think.

## Interview 1: trader, 30 minutes

**Topic: one coin game that keeps changing.**

:::dlg
**Interviewer:** I flip a fair coin three times. You get ₹1 for every head. What would you pay?

**Candidate:** The average is 1.5 heads, so up to ₹1.50.

**Interviewer:** Now you may re-flip *one* coin after you see all three.

**Candidate:** I re-flip a tail if there is one, and that adds half a head. There is a tail unless I got three heads, so with chance 7/8. The value is 1.5 + 7/16, about 1.94.

**Interviewer:** Now I also have three coins, and one re-flip. Whoever has more heads wins ₹10. A tie pays nothing. I flip first, and you see my final result. What is the game worth to you?

**Candidate:** I'd expect it to be good for me, because I act last, but only slightly. Let me find your result first. You re-flip a tail if you have one. You end with three heads if you got three at once, 1/8, or two and then a head, 3/8 times 1/2. Together 5/16. Two heads: two and a failed re-flip, 3/16, or one and a success, 3/16: 6/16. One head: one and a failure, 3/16, or none and a success, 1/16: 4/16. None: 1/16. They add up to 1.

I'd always re-flip a tail as well, because a head never hurts me. So my result has the same distribution as yours. So by symmetry the game is worth zero. I said that acting last would help, but here I have no use for the information.

**Interviewer:** When would you have a use for it?

**Candidate:** If the re-flip could make me worse. For example if I had to re-flip *all* coins. Then I'd do it only when I'm behind.

**Interviewer:** Good. Let's trade. Make me a market on the total number of heads in our six coins, after both re-flips. One wide.

**Candidate:** Each of us averages 1.94, so 3.875 together. I'll say 3.4 at 4.4.

**Interviewer:** I buy at 4.4.

**Candidate:** I'm short one at 4.4. You see your own coins, so you may have three heads. If you do, the fair value is 3 + 1.94 = 4.94, and I've lost half a rupee. If you're guessing, it is still 3.9. I'll go to 4.5 as fair, and I'm short, so I lean up: 4.1 at 5.1.

**Interviewer:** I sell at 4.1.

**Candidate:** So I'm flat, and earned 0.3. You bought and then sold lower, so I think you didn't have a strong view. My fair value goes back towards 4.
:::

:::note What was scored
**Correcting your own guess.** "I said acting last would help, but here I have no use for the information" is the best sentence in the interview. **Checking that chances add up to 1.** **Moving in the right direction** after the trade, with a reason and the position said aloud. A wrong first instinct cost nothing.
:::

## Interview 2: researcher, 45 minutes

**Topic: regression, then a signal, then a fast calculation.**

:::dlg
**Interviewer:** You regress $y$ on $x$ and get a slope of 2 with a standard error of 0.5. I give you the same data twice, so every row appears two times. What changes?

**Candidate:** The slope stays at 2, because the averages are the same. The software thinks it has twice the data, so the standard error falls by about $\sqrt2$, to 0.35. That is false precision. Clustering by the original row would repair it.

**Interviewer:** Now I add noise to $x$.

**Candidate:** The slope shrinks towards zero. It is multiplied by the variance of the real $x$ over the total variance. If the noise is as large as the signal, the slope goes to 1. Noise in $y$ would not bias it. It would only make it less certain.

**Interviewer:** You have 200 signals and 1,000 days. How do you combine them to predict tomorrow's return?

**Candidate:** With 200 columns, 1,000 rows and returns that are nearly all noise, ordinary least squares would mostly fit noise. I'd start with something almost stupid: standardise each signal, give it the sign that its economic reason suggests, and average. That is my base. Then ridge, with the penalty chosen by walking forward in time, not by random folds. I'd compare them on later data, with the uncertainty of the difference.

**Interviewer:** Ridge beats the average by 0.1 in Sharpe over two years. Do you use it?

**Candidate:** The error of a Sharpe ratio over two years is about 0.7. The error of the *difference* is smaller, because both strategies make similar bets. If their correlation is 0.9, it is about $0.7 \times \sqrt{2 \times 0.1} = 0.3$. So 0.1 tells me nothing. I'd take the simpler one, or mix the two.

**Interviewer:** Different subject. Two independent normals with mean 0 and variance 1. What is the average of the larger one?

**Candidate:** Larger = (sum + absolute difference) / 2. The sum averages 0. The difference is normal with sd $\sqrt2$, and the average size of a normal is 0.8 sd. So $0.8 \times 1.414 / 2 = 0.56$. Exactly, it is $1/\sqrt\pi = 0.564$.

**Interviewer:** And of a hundred of them?

**Candidate:** I'd estimate it. The largest of 100 sits where about 1 in 100 lies above, which is 2.33. The average is a bit higher, because the tail is stretched out: 2.5.

**Interviewer:** Tell me about a project where you were wrong.

**Candidate:** *(One real story, two minutes: what you believed, what the data showed, how you found the mistake, and what you do differently now.)*
:::

:::note What was scored
**"0.1 tells me nothing", with a number behind it.** Many candidates choose the higher Sharpe. **Starting with a simple base.** **Estimating the last question** and not freezing, because there is no neat formula. And a real mistake, told without excuses.
:::

## Interview 3: fit, 20 minutes

They want to know if you will still like this job after a bad month, and whether others can work with you.

| Question | What they want to hear | Weak answer |
|---|---|---|
| **Why trading?** | A real reason tied to the work: quick feedback, clear scores, hard problems with other people | "I'm passionate about markets", without an example. Or only the money |
| **Why this firm?** | One specific fact about how they work, and why it suits you | Something true for all of them |
| **Why leave your current field?** | What you want more of. Never a complaint | "My job is boring" |
| **Tell me about a bet or a decision that lost.** | Good decision or bad decision? You can tell the difference | "I should have known" |
| **How do you react when a colleague shows that you are wrong?** | An example, with the result | "I'm open to feedback" |
| **What would you do with a strategy that has lost for three months?** | Compare the loss with what the backtest said was normal. Decide on limits before, not during | "Switch it off" or "believe in it" |

```text Good decision, bad result: how to tell the story
What I knew         "The test showed +2% with a range from +0.5% to +3.5%."
What I decided      "We launched, with a limit: switch off if returns rise above 9%."
What happened       "Returns hit 9.4% after three weeks. We switched off."
What I judge        "The launch was right with what we knew, and the limit saved us.
                     The mistake was that I tested on too few heavy buyers. I now check that first."
```

If you come from data science or machine learning, prepare the question "what do you do that we need?". Good material: you design honest tests, you have put models into production, and you know how a system behaves when the data changes. Say it with one example, and then say plainly what you are still learning.

## Score yourself

Give 0, 1 or 2 for each line. **Below 8:** repeat the topic pages. **8 to 11:** one mock a day for two weeks. **12 or more:** apply.

| Skill | 0 | 1 | 2 |
|---|---|---|---|
| Rough answer first | never | sometimes | every time |
| Arithmetic | needs paper | slow, but right | while talking |
| Checks the result | no | if asked | alone |
| Reacts to a trade | wrong way | right way, no reason | right way, with reason and position |
| Reacts to a hint | ignores it | uses it | says what it changes |
| Doubts a good result | no | names one risk | names the risk and a test for it |
| Talks while thinking | silent | in bursts | all the time, clearly |

## Practising with another person

:::walk
1. **Find a partner**, not necessarily a mathematician. Give them the questions and the answers.
2. **They must interrupt.** After every answer, right or wrong: "Are you sure?" Your reaction should be the same both times: check it, and say why.
3. **They change the rules** in the middle: "Now the die has eight sides."
4. **Play the market game** with cards. They may look at one card in secret.
5. **Five minutes at the end:** one thing that was good, and one to change.
:::

:::tip The day before
No new topics. Ten minutes of arithmetic, your project story once aloud, two questions for them, and sleep. A tired mind loses more points than an unread page.
:::

:::keys Key takeaways
- A wrong first guess is fine. Correcting it aloud is worth more than being right.
- Use the size of the uncertainty to answer "is it better?".
- Judge decisions by what was known, not by the result.
- Practise with somebody who interrupts.
:::
