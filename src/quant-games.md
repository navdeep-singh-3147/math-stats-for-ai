eb: Trading firms · 3 of 12
title: Betting games and expected value
lead: Trading interviews are played, not answered. You will quote prices, size bets and change your mind as information arrives. This page covers the four skills being scored and lets you practise each.
meta: Runnable: market.py | 1 simulator
---
## The question behind this page

"I have rolled two dice, hidden. Make me a market on the sum." You say "6.5 at 7.5". They say "I buy at 7.5." What do you do next? Someone who only computes the average of 7 is now stuck. A trader asks why they bought.

## Skill 1: expected value, fast

The **fair value** is the expected payoff. Practise until these take seconds.

```text Example: fair values worth knowing
One die                          3.5
Sum of two dice                  7          (variance 35/6 = 5.83, sd 2.42)
Product of two dice              12.25      (independent: 3.5 x 3.5)
Larger of two dice               161/36 = 4.47
Smaller of two dice              91/36  = 2.53      (they add up to 7)
Square of one die                91/6   = 15.17
Heads in 100 flips               50         (sd 5)
Highest card of 5, values 1-13   about 11.3 with replacement
₹10 if two dice sum to 7         10 x 1/6 = 1.67
```

## Skill 2: making a market

To **make a market** is to quote two prices: a **bid**, where you will buy, and an **ask** (or offer), where you will sell. Whoever asked may trade either side.

:::walk
1. **Find fair value.** For the sum of two dice, 7.
2. **Choose a width** that reflects your uncertainty. If you know the odds exactly, you can be tight: 6.8 at 7.2. If you are guessing the number of petrol stations in Mumbai, be wide.
3. **Say it cleanly:** "6.8 at 7.2, ten up." That means you buy at 6.8 and sell at 7.2, up to ten units.
4. **Update after each trade.** If they buy, they may know something. Move up.
5. **Mind your position.** If you have sold a lot, move your prices up to attract sellers and reduce risk.
:::

:::flow What a trade tells you, and how to react.
n a b 15 60 170 62 | You quote | 6.8 at 7.2 | Centred on your fair value, with width for uncertainty.
n b r 260 10 180 62 | They buy at 7.2 | value may be higher | Someone who knows more buys when your ask is too low. This is adverse selection.
n c t 260 110 180 62 | They sell at 6.8 | value may be lower | Same logic in the other direction.
n d a 520 10 220 62 | Move up: 7.1 at 7.5 | raise fair, re-quote | You are now short. Raising the price reflects new information and makes it likelier that you buy back.
n e a 520 110 220 62 | Move down: 6.5 at 6.9 | lower fair, re-quote | You are now long and would like to sell.
e a b
e a c
e b d
e c e
:::

**How far to move?** By how informative the trade is. If the other side has seen one of the two dice, a buy is strong evidence. If they are trading at random, it tells you nothing.

```python market.py
import numpy as np
from itertools import product
dice = list(product(range(1, 7), repeat=2))
ask = 7.2

# The other side has seen die 1 and buys when their own fair value beats our ask
buys = [(a, b) for a, b in dice if a + 3.5 > ask]
print("they buy when die 1 is", sorted({a for a, _ in buys}))
print("fair value after an informed buy     ", np.mean([a + b for a, b in buys]))

# A mix: with chance q they are informed, otherwise they buy half the time at random
for q in (0.0, 0.3, 0.7, 1.0):
    w = np.array([q * (a + 3.5 > ask) + (1 - q) * 0.5 for a, b in dice]); s = np.array([a + b for a, b in dice])
    print(f"informed with chance {q:.1f}: P(buy) = {w.mean():.2f}, new fair value = {(w * s).sum() / w.sum():.2f}, our expected profit on the sale = {ask - (w * s).sum() / w.sum():+.2f}")
```

You sold at 7.2. If the buyer always knows a die, that sale loses 1.3 on average. A dealer survives by earning the spread from uninformed traders and losing less to informed ones, which is why spreads widen when better-informed people are around.

### When you do not know the answer

"Make a market on the number of windows in this building." Build an estimate from parts and say your interval aloud: "20 floors, about 60 windows each, so 1,200. I'm 90% sure it's between 600 and 2,500, so I'll quote 1,000 at 1,500." If you are asked to tighten, do so, and then update sensibly. The commonest failure is an interval that is far too narrow.

## Skill 3: sizing the bet

An edge is not enough. Bet too much and you go broke with a winning strategy. The **Kelly criterion** picks the fraction of wealth that maximises long-run growth, by maximising the expected *logarithm* of wealth:

$$f^* = p - \frac{1-p}{b} = \frac{\text{edge}}{\text{odds}}$$

You win with probability $p$, and a win pays $b$ for each 1 staked.

:::sim kellySim | Simulator · How much should you bet? | 200 bets, 400 players
:::

```text Example: a 60% coin at even money
f* = 0.60 - 0.40 = 20% of wealth
Growth per bet at f*:    0.6 ln(1.2) + 0.4 ln(0.8)  = +2.0%
Bet 40% (twice Kelly):   0.6 ln(1.4) + 0.4 ln(0.6)  = -0.2%     the typical player shrinks
Bet everything:          one loss and you are out
Every one of these has a positive expected value.
```

In practice people bet **half Kelly** or less: it keeps about three quarters of the growth with half the swings, and protects you when your estimate of $p$ is wrong. In an interview game with a few rounds and chips, bet roughly in proportion to your edge, never everything, and never on a negative edge just to look active.

## Skill 4: changing your mind

Interviewers reveal information step by step. The best move is a small, explicit Bayesian update.

```text Example: a card game
Ten cards numbered 1 to 10. Two are dealt face down. Pays the sum.
Fair value: 2 x 5.5 = 11.
"The first card is an 8."        8 + average of the rest = 8 + 47/9 = 13.22
"The second is lower than it."   lower cards are 1..7, average 4:  12
Say each step: "Given the 8, the rest average 47 over 9, about 5.2."
```

### Classic games

For the theory behind these, see [Game theory](#game-theory).

- **Guess 2/3 of the average.** Everyone picks 0 to 100, and the closest to two thirds of the average wins. The only equilibrium is 0, but people do not reason that far. Choose around 15 to 25 against a normal group, and explain why.
- **Winner's curse auction.** A company is worth between 0 and 100 to its owner, uniformly, and 1.5 times that to you. The owner knows its value and accepts any bid at or above it. You bid 60. If accepted, its value averages 30, and is worth 45 to you, so you lose 15. For *any* bid $b$ you get $0.75b$ for $b$. Bid zero.
- **Paying to look.** You may pay to see information before betting. The most it is worth is (expected value with it) − (expected value without). If it would never change your action, it is worth nothing.

:::say Say it in the interview: when they trade against you
"You bought at 7.2, so either you like the high side or you have seen something. I'll move my fair value up a little, to about 7.3, and I'm now short one, so I'd rather buy than sell. My new market is 7.1 at 7.5. If you buy again, I'll assume you're informed and move further."
:::

Next: [the full routine and a playable game](#market-game).

## Mental arithmetic that comes up

- $37 \times 43 = 40^2 - 3^2 = 1591$. Use differences of squares.
- $1/7 = 0.142857$, $1/6 = 0.1667$, $1/9 = 0.111$, $1/11 = 0.0909$, $1/13 = 0.0769$.
- $\sqrt{n}$ near a square: $\sqrt{50} \approx 7 + 1/14 = 7.071$.
- $e^{-1} = 0.368$, $e^{-2} = 0.135$, $e^{-3} = 0.050$, $\ln 2 = 0.693$.
- More, with a timed trainer: [Mental maths](#mental-math).
- **Rule of 72:** at $r$% growth, doubling takes about $72/r$ periods.

## Traps

- **Quoting a width of zero** or refusing to quote.
- **Not moving** after being hit several times on the same side.
- **Forgetting your position.** Keep a running count aloud: "I'm short two at an average of 7.3."
- **Chasing losses** by raising the stake. Bet size depends on edge, not on the last result.

## Practice

:::qa [Betting games|1] I flip four coins and pay you ₹1 for each head, squared (so three heads pay ₹9). What is a fair price?
$E[X^2] = \mathrm{Var}(X) + E[X]^2 = 1 + 4 = 5$. So ₹5, not ₹4.
:::

:::qa [Betting games|2] You may bet up to ₹100, at even money, on a coin that came from a bag where half the coins are fair and half are 70% heads. You see one flip first: heads. How much do you bet on heads?
Posterior for the biased coin: $\frac{0.7}{0.7 + 0.5} = 0.583$. $P(\text{heads}) = 0.583 \times 0.7 + 0.417 \times 0.5 = 0.617$. The edge at even money is $2(0.617) - 1 = 23\%$. If ₹100 is all your money, Kelly says about ₹23. If ₹100 is small to you, bet all of it, since the growth argument only matters when stakes are large relative to wealth.
:::

:::qa [Betting games|2] Two players alternately roll a die. The first to roll a six wins ₹100. How much would you pay to go first and not second?
First player: $w = \frac16 + \frac{25}{36}w$, so $w = 6/11$. Values: ₹54.5 against ₹45.5. Going first is worth ₹9.09.
:::

:::qa [Betting games|3] A deck has 26 red and 26 black. I deal cards face up, one at a time. At any moment you may say "red", and you win if the next card is red. You must say it once (at the last card if you never spoke). What is the best strategy?
Every strategy wins with probability exactly 1/2. At any point, the chance that the *next* card is red equals the chance that the *last* card is red, by symmetry. So stopping now is worth the same as waiting for the last card, whatever has been shown. In formal terms, the share of red cards remaining is a martingale, so by optional stopping its expected value at your stop is 1/2.
:::

:::qa [Betting games|3] You can pay ₹1 to see one of two dice before deciding whether to pay ₹7 for their sum. Is the look worth it?
Without looking, the game is worth 0: you pay 7 for an average of 7. With a look at die $a$, you play if $a + 3.5 > 7$, so for 4, 5 and 6, with gains 0.5, 1.5 and 2.5. The expected gain is $(0.5 + 1.5 + 2.5)/6 = 0.75$. That is less than ₹1, so do not pay. The value of information is ₹0.75.
:::

:::keys Key takeaways
- Quote both sides, with a width that matches your uncertainty.
- Every trade against you is information. Move, and track your position.
- Kelly: edge over odds. Beyond twice Kelly you shrink.
- Information is worth only what it changes in your decision.
:::

## References

1. Jane Street. [Probability and markets](https://www.janestreet.com/probability-markets/). The firm's own guide to probability, expected value and making markets.
2. techinterview.org. [What quant trading is and how the interview works](https://www.techinterview.org/post/3233476834/what-is-quant-trading-interview/). Compares firms; reports that Jane Street opens with a probability conversation and no timed arithmetic test.
3. eFinancialCareers. [Electronic trading interview questions](https://www.efinancialcareers.com/news/electronic-trading-interviews). Collected candidate submissions.
