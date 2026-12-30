eb: Applied · 3 of 7
title: Bandits: learning while earning
lead: An A/B test learns first and earns later. A bandit does both at once, by sending more traffic to whatever is working. This page explains the main algorithms with small numbers, when to use them, and when they mislead you.
meta: Runnable: bandit_race.py, contextual.py
---
## The question behind this page

You have ten headlines for a news story that will be read for six hours. An A/B test would finish tomorrow, when nobody cares. You need to find a good headline *while people are reading*. The name comes from slot machines ("one-armed bandits"): several machines, unknown payouts, limited coins.

## Explore or exploit

At every visit you face one choice.

- **Exploit**: show the option that looks best so far, and earn now.
- **Explore**: show another one, and learn something that may help later.

Only exploiting can lock you onto a lucky early leader. Only exploring wastes traffic on losers. Every bandit algorithm is a rule for balancing the two.

**Regret** measures how well it did: how much you lost compared with always showing the best option, if you had known it.

```text Example: regret of an A/B test
Headline A clicks 10%, headline B 8%.   10,000 visitors, split equally.
Always the best:   10,000 x 10%                 = 1,000 clicks
A/B test:          5,000 x 10% + 5,000 x 8%     =   900 clicks
Regret                                          =   100 clicks, the price of learning
```

## Three algorithms, from simple to clever

:::flow How each algorithm decides what to show next.
n v bx 15 120 120 56 | New visitor | what to show? | The same decision, made thousands of times.
n a b 190 10 170 56 | Epsilon-greedy | flip a coin | 90% of the time show the best so far. 10% of the time show a random one.
n b a 190 120 170 56 | UCB | be optimistic | Give each option its average plus a bonus for being little known, and show the highest.
n c t 190 230 170 56 | Thompson | draw a guess | Draw one plausible rate for each option from its posterior, and show the highest draw.
n o t 440 120 130 56 | Show it | click or not | Observe the result.
n u bx 630 120 120 56 | Update | counts | Add one view, and a click if there was one. Then the next visitor arrives.
e v a
e v b
e v c
e a o
e b o
e c o
e o u
:::

### 1. Epsilon-greedy

Show the current best 90% of the time and a random option 10% of the time. It takes three lines of code and is a decent start. Its weakness: it goes on wasting 10% forever, and explores hopeless options as often as promising ones.

### 2. UCB: optimism when unsure

**UCB** stands for upper confidence bound. Score each option by "how good could it plausibly be?":

$$\text{score}_i = \bar x_i + \sqrt{\frac{2\ln t}{n_i}}$$

The first part is its average so far. The second is a bonus that shrinks as you show it more ($n_i$), and grows slowly with total time ($t$).

```text Example: after 100 visitors
          Shown    Clicks    Average    Bonus sqrt(2 ln 100 / n)     Score
A            80        16      0.20       0.34                        0.54
B            20         3      0.15       0.68                        0.83    <- show B
A looks better. But B has hardly been tried and might be much better. Test it.
```

If B is good, you win. If it is bad, its average falls, and you stop. Either way the doubt shrinks.

### 3. Thompson sampling

Keep a Beta distribution for each option. For every visitor, draw one random value from each, and show the option with the highest draw.

```text Example: the same data, starting from Beta(1, 1)
A: Beta(17, 65)   centred near 0.21, narrow
B: Beta(4, 18)    centred near 0.18, wide

Visitor 101:   draw A = 0.19, draw B = 0.27     -> show B
Visitor 102:   draw A = 0.22, draw B = 0.14     -> show A
B is shown in proportion to the chance that it is really the better one, about one time in three.
```

It needs no tuning, copes with delayed results, and works well in practice, so it is the usual default.

```python bandit_race.py
import numpy as np
rng = np.random.default_rng(179)
true = np.array([0.05, 0.05, 0.06, 0.08]); K, T, runs = 4, 10_000, 200

def play(rule):
    n = np.zeros((runs, K)); w = np.zeros((runs, K)); R = np.arange(runs)
    for t in range(T):
        if t < K: a = np.full(runs, t)
        elif rule == "equal split": a = np.full(runs, t % K)
        elif rule == "greedy": a = (w / n).argmax(1)
        elif rule == "epsilon 10%": a = np.where(rng.random(runs) < .1, rng.integers(0, K, runs), (w / n).argmax(1))
        elif rule == "UCB": a = (w / n + np.sqrt(2 * np.log(t + 1) / n)).argmax(1)
        elif rule == "UCB, small bonus": a = (w / n + np.sqrt(2 * .08 * .92 * np.log(t + 1) / n)).argmax(1)
        else: a = rng.beta(w + 1, n - w + 1).argmax(1)
        n[R, a] += 1; w[R, a] += rng.random(runs) < true[a]
    return (n * (true.max() - true)).sum(1), n[:, 3] / T

print(f"{'rule':20}{'clicks lost':>12}{'worst 10% of runs':>20}{'traffic to the best':>22}")
for r in ("equal split", "greedy", "epsilon 10%", "UCB", "UCB, small bonus", "Thompson"):
    lost, share = play(r); print(f"{r:20}{lost.mean():12.0f}{np.quantile(lost, .9):20.0f}{share.mean():22.0%}")
```

Read the "worst 10%" column. Pure greed can lock on to a poor option and never recover. Textbook UCB explores too much here, because its bonus is built for outcomes anywhere from 0 to 1, while click rates vary far less. Scaling the bonus to the real spread helps a great deal.

## Contextual bandits: the best option depends on who

Perhaps students prefer one headline and professionals another. A **contextual bandit** learns a model that predicts the reward from the visitor's features and the option. Then it explores using the uncertainty of that model. This is the simplest useful form of personalisation, and the step between A/B testing and full reinforcement learning.

```python contextual.py
import numpy as np
rng = np.random.default_rng(181); T = 20_000
rate = {("student", "A"): .10, ("student", "B"): .04, ("professional", "A"): .04, ("professional", "B"): .09}
def run(context):
    c = {}; clicks = 0
    for _ in range(T):
        who = "student" if rng.random() < .5 else "professional"
        key = lambda x: (who if context else "all", x)
        x = max("AB", key=lambda x: rng.beta(*c.get(key(x), (1, 1))))
        y = rng.random() < rate[who, x]; clicks += y
        a, b = c.get(key(x), (1, 1)); c[key(x)] = (a + y, b + 1 - y)
    return clicks / T
print(f"one best headline for everybody: {np.mean([run(False) for _ in range(20)]):.2%}")
print(f"best headline for each kind    : {np.mean([run(True) for _ in range(20)]):.2%}   (ideal 9.50%)")
```

For everybody together, A and B look nearly the same (7.0% against 6.5%). Knowing who is reading is worth over a third more clicks.

## Bandit or A/B test?

| | A/B test | Bandit |
|---|---|---|
| Goal | Know the effect precisely | Earn the most along the way |
| Traffic | Fixed split | Moves to the leader |
| Good for | Product decisions, several metrics, long-term effects | Headlines, ads, promotions, many short-lived options |
| Result arrives | May be weeks later | Should be quick |
| At the end | A trustworthy estimate for every option | Good for the winner, poor for the losers |

:::warn Three ways a bandit misleads you
**Biased averages.** Options that start unlucky are dropped, and their low average is never corrected. Do not read a bandit's losing averages as facts.

**Changing times.** If option B happened to get more traffic at the weekend, when everybody clicks more, B looks better than it is. Compare within the same period, or keep a small fixed random share.

**A narrow reward.** It will maximise precisely what you measure. Reward clicks and you get clickbait.
:::

## Running one safely

:::walk
1. **Reward**: something quick that matters. If purchases are slow, use a proxy that you have checked against them.
2. **Minimum share**: never let an option fall below, say, 2%. This keeps learning alive and allows for change.
3. **Log the probability** with which each option was shown. With it you can later estimate how any other rule would have done.
4. **Batch updates**: update each hour and not after each visitor. Thompson sampling handles this well.
5. **Forget slowly**: if tastes change, discount old data, for example by 1% a day.
6. **Hold out** a small random group, to prove that the bandit beats a simple rule.
:::

:::say Say it in the interview: "when would you use a bandit instead of an A/B test?"
"When the cost of showing a worse option during the test matters more than knowing exactly how much worse it is. Headlines, promotions and ad creatives fit: many options, quick feedback, and a short life. I'd use Thompson sampling with a minimum share for each option. For a product change that we'll live with for years, I'd use an A/B test, because I need unbiased effects on several metrics, including slow ones like retention. A bandit's estimates for the losing options are unreliable, since it stops collecting data on them."
:::

## Traps

- **Using ordinary p-values on bandit data.** The sample sizes depended on the results, so they are not valid.
- **Delayed feedback.** If purchases arrive after three days, the bandit first learns that everything fails.
- **Too many options for the traffic.** With 1,000 visitors a day, 50 options never get a fair chance.

## Practice

:::qa [Bandits|1] What is regret?
The reward you lost by not always choosing the best option, if you had known it. A good algorithm's regret grows more and more slowly, because it makes mistakes less and less often.
:::

:::qa [Bandits|2] Epsilon-greedy explores 10% of the time, forever. How would you improve it?
Lower the exploration rate over time, for example $\epsilon = c/t$, or explore only options that could still plausibly be the best, which leads to UCB or Thompson sampling. If tastes change, keep a small constant share of exploration after all.
:::

:::qa [Bandits|2] A bandit ran for a week. Option A had 95% of the traffic with an 8% click rate, and B had 5% with 5%. Your manager says "B is 3 points worse". Is that right?
B is probably worse, but not by a known 3 points. It lost traffic *because* it started badly, so its average is biased downward, and it has little data. It may also have been shown at different times. For a reliable size of the difference, run a short fixed split.
:::

:::qa [Bandits|3] Why does Thompson sampling show an option exactly as often as its probability of being the best?
Each draw is one plausible version of the truth, given the data. In that version, one option is the best, and we show it. So option $i$ is chosen exactly when $i$ is the best in the drawn version, which happens with the posterior probability that $i$ is the best. As evidence builds, that probability goes to one for the true winner, and exploration fades without a tuning knob.
:::

:::keys Key takeaways
- Explore to learn, exploit to earn. Regret measures the balance.
- Thompson sampling is the usual default. Keep a minimum share for each option.
- Bandits suit many short-lived options with quick feedback.
- Do not trust a bandit's averages for the options that it dropped.
:::

## References

1. Russo, Van Roy, Kazerouni, Osband and Wen. [A tutorial on Thompson sampling](https://arxiv.org/abs/1707.02038). Starts from the click-or-no-click case used here, then covers recommendation and other problems, and says when the method does not work well.
2. Johari, Pekelis and Walsh. [Always valid inference](https://arxiv.org/abs/1512.04922). Why ordinary p-values fail when the sample size depends on the results, and how to repair them for A/B tests.
