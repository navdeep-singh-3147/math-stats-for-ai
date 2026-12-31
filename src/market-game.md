eb: Trading firms · 4 of 12
title: Playing the market-making game
lead: The best-known round at trading firms: you quote prices on something hidden, and an experienced trader attacks them. Learn a routine for each turn, see full games written out, and then play against a computer.
meta: Runnable: spread.py | Playable game
---
## The question behind this page

You know that a market is a bid and an ask, from [Betting games](#quant-games). Now the game lasts fifteen minutes. Cards are turned over, you already own four contracts, and the trader has just bought from you for the third time. What do you say in the next five seconds?

You need a routine, because there is no time to invent one.

## The routine for every turn

:::flow Say each step aloud. The trader scores your reasoning as well as your prices. Click a box.
n a b 15 90 135 62 | 1. Fair value | known + average | Add what is visible to the average of what is hidden.
n b b 185 90 135 62 | 2. Adjust | for their trades | If they bought, raise it. If they sold, lower it. More if they seem to know something.
n c a 355 90 135 62 | 3. Lean | for your position | If you own too much, lower both prices a little, so that people buy from you.
n d a 525 90 135 62 | 4. Width | for uncertainty | Wide when a lot is hidden. Narrow when almost everything is known.
n e t 695 90 120 62 | 5. Say it | bid at ask, size | "16 at 18, two up." Then your position: "I'm long one."
e a b
e b c
e c d
e d e
:::

```text One turn, spoken
"Three dice are still hidden, so 10.5, plus the 9 showing: fair is 19.5.
 You bought last time, so I'll call it 19.8.
 I'm short one, so I'd rather buy: move up a little more, 20.
 Three dice have a spread of about 3, so I'll be two wide.
 19 at 21, one up. I'm short one at 18.5."
```

## Play it

Five dice are hidden. The contract pays their sum. Every two rounds, one die is turned over. In each round you quote a bid and an ask, and a computer trader decides. Some traders have secretly seen two of the dice. Others are guessing.

:::sim mmSim | Game · Make a market on five dice | eight rounds
:::

**What to try.** First, quote the same prices whatever happens, and see how the informed traders empty your pocket. Then move by about 0.5 after each trade. Then compare very wide with very narrow quotes. Play at least ten games before you judge a style, because luck is large in a single game.

A program played thousands of these games with fixed rules. Use its results as your target:

| Style | Average result | Typical swing | Games won |
|---|---|---|---|
| Follows the dice, but ignores trades and position. 3 wide | about 0 | 7.8 | 57% |
| Moves 0.5 after each trade, leans 0.25 for each contract. 3 wide | +1.9 | 4.4 | 68% |
| Moves 1 after each trade, leans 0.25. 4 wide | +2.2 | 3.3 | 64% |

Reacting to trades makes the difference between nothing and a steady profit, and it cuts the swings by about half.

## How wide?

Too narrow, and informed traders take your money. Too wide, and nobody trades. Between them is a best width.

```python spread.py
import numpy as np
rng = np.random.default_rng(191); n = 400_000
dice = rng.integers(1, 7, (n, 5)); true = dice.sum(1)
for share in (0.2, 0.6):
    informed = rng.random(n) < share
    # an informed trader has seen two dice; the others have a noisy opinion around the fair value
    view = np.where(informed, dice[:, :2].sum(1) + 10.5, 17.5 + rng.normal(0, 2.0, n))
    print(f"\n{share:.0%} of traders are informed")
    print("half-width   trades   profit per trade   profit per 100 visitors")
    for h in (0.5, 1, 1.5, 2, 3, 4):
        buy, sell = view > 17.5 + h, view < 17.5 - h
        pnl = np.where(buy, 17.5 + h - true, 0) + np.where(sell, true - (17.5 - h), 0)
        print(f"{h:7.1f} {np.mean(buy | sell):11.0%} {pnl.sum() / (buy | sell).sum():14.2f} {100 * pnl.mean():20.0f}")
```

Two lessons. With few informed traders there is a best width, about 2, and it is neither the narrowest nor the widest. With many informed traders, almost every width loses money: only a very wide quote earns a little, and then hardly anyone trades. That is why real spreads jump before news.

:::note In the interview you may be told how wide to be
"Make it one wide." Then the only thing left is where to put the middle. Lean harder: move after every trade, and use your position.
:::

## How far should you move after a trade?

Think of two people who might have traded. One guesses. One knows something. Mix the two.

```text Two dice. You quote 6.5 at 7.5, and they buy.
If they were guessing        a purchase says nothing                   fair stays      7.0
If they saw one die          they bought because 3.5 + die > 7.5,
                             so the die is 5 or 6: 3.5 + 5.5           fair is         9.0
You think 30% are informed. The informed buy 1/3 of the time, the guessers 1/2.
Chance that this buyer was informed = 0.3 x 1/3 / (0.3 x 1/3 + 0.7 x 1/2) = 0.10/0.45 = 22%
New fair value = 0.78 x 7.0 + 0.22 x 9.0                                               7.4
```

**A rule for the table:** move by about half of your half-width after one trade. Move by a full half-width after a second trade on the same side. After a third, assume that they know, and ask yourself what they could have seen.

## Leaning with your position

You are long three contracts. If the hidden value turns out low, you lose three times. So make it more attractive to buy from you than to sell to you.

```text Fair value 18, usual quote 17 at 19
Position       Lean                         Quote
flat           none                         17 at 19
long 3         -0.25 for each contract      16.25 at 18.25
short 2        +0.25 for each contract      17.5 at 19.5
```

You give up a little average profit to carry less risk. How much depends on how much you can afford to lose. In a game with 100 chips, be careful when one bad result could cost 20.

## A full game, written out

The contract pays the sum of three cards, each worth 1 to 13. The average is $3 \times 7 = 21$.

:::dlg
**Trader:** Make me a market, four wide.

**You:** Each card averages 7, so fair is 21. I'll say 19 at 23, one up.

**Trader:** I buy at 23.

**You:** I'm short one at 23. You may have seen a high card, so I'll raise my fair value to 22. And I'm short, so I'd like to buy: 20.5 at 24.5.

**Trader:** I buy again.

**You:** Two buys. Now I think you've seen something. If one card were a king, fair would be 13 + 14 = 27. I'll go halfway, to 24.5, and lean up: 23 at 27. I'm short two, at an average of 23.75.

**Trader:** The first card is a 5.

**You:** That lowers it. The other two average 14, so 19 from what I can see. But you bought twice at 23 and above, so you've probably seen a high card among the other two. If one is around 11: 5 + 11 + 7 = 23. I'll say 21 at 25.

**Trader:** I sell at 21.

**You:** Interesting. You bought at 24.5 and sold at 21, so you've locked in a loss of 3.5 on that pair. Perhaps the 5 changed your mind too, which would mean that you had not seen it. I'm now short one. My average sale is 23.75, and I bought one back at 21.

**Trader:** The second card is a 9.

**You:** 14 showing, and one card averaging 7, so 21. Only one card is hidden, with a spread of about 4. I'll stay at 19 at 23.
:::

**What was scored?** Prices moved after every event. The position was said aloud. The candidate asked *why* the trader acted. And the last quote went back to the arithmetic when the facts became clear.

## When they set a trap

| Trap | What it looks like | Answer |
|---|---|---|
| **Free money** | They offer to sell at 20, and your fair value is 21 | Buy, and then ask why they offered. Update |
| **Your prices cross theirs** | You bid 22, and someone else offers 21 | Buy their 21 first. Never quote through a better price |
| **Correlated contracts** | Markets on the sum of two dice, and on the first die | Keep them consistent: the sum is the first die plus 3.5 |
| **Pressure** | "Are you sure? Everybody else said 25." | "What do they know that I don't? If nothing, I stay at 21." |
| **Too tight** | "Make it 0.2 wide on the population of Peru." | Say that it is uncomfortable, quote, and move fast after a trade |

```text Free money across two markets
Market A:  sum of two dice           7.6 at 8.0
Market B:  sum of the SAME two dice  6.9 at 7.4
Buy in B at 7.4, sell in A at 7.6:   +0.2, whatever the dice show
```

Recent online tests include a section where you scan order books for exactly this [[1]]. Look for one bid that is higher than another ask.

:::say Say it in the interview: when you are losing
"I'm down six. I sold three times below what you were willing to pay, so I moved too slowly. My fair value is now 24, and I'm short three. I'd pay a little over fair to buy one back, because another high card would hurt me. 24 at 26." That is worth more than a lucky profit. It shows that you can lose and still think.
:::

## Traps

- **Silence.** The game is scored on reasoning. Speak while you calculate.
- **Moving the wrong way.** They *buy*, so you go *up*. Practise until it is a reflex.
- **Forgetting the visible cards.** Recompute from the start each time something is shown.
- **Defending an old price.** The last trade is history. Only the next one matters.
- **Playing to get even.** After a loss, use the same sizes and the same routine.

## Practice

:::qa [Market making|1] You quote 10 at 12 and get hit on both sides: one person buys and another sells. What happened?
You sold at 12 and bought at 10, so you made 2 and have no position. That is the business: earn the spread, carry little risk.
:::

:::qa [Market making|1] Make a market on the number of heads in 10 coin flips. Then I tell you that the first 4 were all heads.
Before: fair is 5, with a spread of 1.6, so perhaps 4.5 at 5.5. After: 4 plus half of 6 is 7. The remaining spread is $\sqrt{6}/2 = 1.2$, so 6.6 at 7.4 is reasonable.
:::

:::qa [Market making|2] You think fair is 50. I offer to buy or sell at 52, my choice of side for you: you may trade once. What do you do, and how much?
Sell at 52: 2 of edge. How much depends on your uncertainty. If your value has a spread of 2, that is a strong bet. If it is a wild guess with a spread of 20, a small one. Then think about why I am at 52. If I probably know more than you, the edge may be an illusion.
:::

:::qa [Market making|2] I roll a die and look at it. You must quote a two-wide market, and I trade with you once if I like. Which middle is best for you?
I buy if the die is above your ask, and sell if it is below your bid. Take 2.5 at 4.5. I buy on 5 and 6 (you lose 0.5 and 1.5) and sell on 1 and 2 (you lose 1.5 and 0.5). The average loss is $4/6 = 0.67$. By symmetry the middle of 3.5 is the best choice, and you still lose: the other side knows everything. Say so. "I would want to be five wide, or not to play."
:::

:::qa [Market making|3] Traders are informed with chance $q$. The value is 0 or 100, equally likely. The informed know which. The others buy or sell at random. What bid and ask give zero average profit?
The ask is the average value given that someone buys. $P(\text{buy}\mid 100) = q + \frac{1-q}{2} = \frac{1+q}{2}$, and $P(\text{buy}\mid 0) = \frac{1-q}{2}$. So the ask is $100 \times \frac{1+q}{2} = 50(1+q)$, and by symmetry the bid is $50(1-q)$. The spread is $100q$: it exists only because of informed traders. This is the Glosten-Milgrom model.
:::

:::qa [Market making|3] You may quote as wide as you like, but your rival quotes too, and people trade at the best price. What changes?
Competition pushes the spread down to the level where the average profit is zero, which is the cost of trading with informed people plus your costs. If you quote wider, you get no trades. If you quote tighter, you get all the informed ones too. So a new market maker who suddenly trades a lot should ask what is wrong with the price.
:::

:::keys Key takeaways
- Five steps each turn: fair, adjust, lean, width, say it.
- A trade is information. Same side twice: move more.
- Lean against your position. Say your position aloud.
- There is a best width, and it grows with the share of informed traders.
:::

## References

1. QuantVault. [Optiver online assessment](https://quantvault.org/optiver-online-assessment.html). Mentions a 2026 module where candidates look for arbitrage across 20 order books in 8 minutes.
2. techinterview.org. [Optiver trading game rounds](https://www.techinterview.org/post/3233476019/optiver-trading-game-rounds/). Says that interviewers judge three things: a middle that you can defend, a width that fits your uncertainty, and the right reaction when somebody trades.
3. Jane Street. [Probability and markets](https://www.janestreet.com/probability-markets/). The firm's guide to probability, expected value and making markets.
