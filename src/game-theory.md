eb: Trading firms · 5 of 12
title: Game theory, auctions and bluffing
lead: In probability questions the world does not care what you do. In game theory another person does, and is trying to win. This page covers equilibrium, mixed strategies, auctions and bluffing, with games small enough to solve by hand.
meta: Runnable: solve_game.py
---
## The question behind this page

"We each write down 1, 2 or 3. If we match, I pay you that number. If not, you pay me 1. How do you play?" If you always choose 3, I will never choose 3. If I know that you know that, I may choose it after all. You need a way to stop this circle.

## Two ideas that solve most games

### 1. Remove bad choices

A choice is **dominated** if another one is at least as good against everything the opponent can do. Cross it out. Then look again: the opponent has fewer good answers too.

```text Two shops choose a price. Profits shown as (yours, theirs)
                 They: low      They: high
You: low          5, 5            9, 2
You: high         2, 9            7, 7
Against low, you prefer low (5 > 2). Against high, you prefer low (9 > 7).
"High" is dominated. The same holds for them. Both end at 5, 5, although 7, 7 was possible.
```

This is the **prisoner's dilemma**. Good choices for each person can lead to a bad result for both.

### 2. Equilibrium: nobody wants to change

A **Nash equilibrium** is a pair of strategies where neither player gains by changing alone. In the table, low-low is one. High-high is not, because each would like to cut the price.

## Mixed strategies: when you must be unpredictable

In penalty kicks and rock-paper-scissors, any fixed choice loses. You must choose at random, with the right chances.

**The trick:** choose your chances so that your *opponent* does not care what they do. If they did care, they would have a best answer, and you would be exploitable.

```text Matching coins with uneven payments
Both show heads: you win 3.   Both show tails: you win 1.   Different: you lose 2.
You show heads with chance p.
If they show heads, you get:   3p - 2(1-p) = 5p - 2
If they show tails, you get:  -2p + 1(1-p) = 1 - 3p
Make them equal:               5p - 2 = 1 - 3p     ->   p = 3/8
Value of the game:             5 x 3/8 - 2         =   -1/8
You lose 1/8 a round, however well you play. Ask for a fee of at least 1/8, or do not play.
```

Notice that you show heads *less* often than tails, although heads pays you more. If you showed it often, they would simply stop showing heads.

:::flow How to solve a two-person game. Click a box.
n a b 15 80 140 60 | Write the table | your payoff | Rows are your choices, columns are theirs.
n b b 190 80 140 60 | Cross out | dominated choices | Repeat until nothing more can be removed.
n c a 365 80 150 60 | Stable cell? | nobody would move | Look for a cell that is best in its column for you and best in its row for them.
n d t 570 15 180 60 | Pure equilibrium | done | Play it every time.
n e t 570 145 180 60 | Mix | make them indifferent | Choose chances so that every choice of theirs gives the same result.
e a b
e b c
e c d yes
e c e no
:::

A computer solves any such game as a small optimisation problem.

```python solve_game.py
import numpy as np
from scipy.optimize import linprog
def solve(A):
    """A[i][j] = what the row player wins. Returns the row player's mix and the value of the game."""
    A = np.array(A, float); m, n = A.shape
    # maximise v so that the mix earns at least v against every column
    r = linprog(np.r_[np.zeros(m), -1], A_ub=np.c_[-A.T, np.ones(n)], b_ub=np.zeros(n),
                A_eq=[np.r_[np.ones(m), 0]], b_eq=[1], bounds=[(0, 1)] * m + [(None, None)])
    return r.x[:m].round(3), round(r.x[-1], 3)

print("uneven coins           ", *solve([[3, -2], [-2, 1]]))
print("rock paper scissors    ", *solve([[0, -1, 1], [1, 0, -1], [-1, 1, 0]]))
print("match 1, 2, 3 or pay 1 ", *solve([[1, -1, -1], [-1, 2, -1], [-1, -1, 3]]))
```

The last line answers the opening question. You choose 1 most often and 3 least often, and the game loses a little on average.

## Bluffing, in one small poker game

You get either an ace or a queen, with equal chance. The opponent has a king. There are 2 chips in the pot. You may bet 2 or give up the hand. If you bet, they may call or fold.

An ace always bets. How often should a queen bet?

:::walk
1. **Make them indifferent to calling.** They pay 2 to win 4 (the pot plus your bet). Calling breaks even if they win one time in three.
2. **So one third of your bets must be bluffs.** You bet every ace. For every two aces, bluff with one queen: bet half of your queens.
3. **Make yourself indifferent to bluffing.** A bluff wins 2 if they fold and loses 2 if they call. So they must call half the time.
4. **Result.** Neither side can improve.
:::

```text What the bluff is worth to you
Without bluffing     they fold every time you bet. You win the pot of 2 half the time       = 1.00
With perfect bluffs  ace (1/2):   called half the time: 4, otherwise 2, average 3           = 1.50
                     queen (1/2): 0 on average, by step 3                                   = 0.00
                     total                                                                  = 1.50
Bluffing makes your good hands more valuable, because people must pay to see them.
```

**General rule.** For a bet of size $B$ into a pot of size $P$, bluffs should be $\frac{B}{P + 2B}$ of your bets, and the other side should call $\frac{P}{P + B}$ of the time.

**Pot odds.** If it costs 2 to win 4, you need to win more than $\frac{2}{2 + 4} = 33\%$ of the time. Every trading decision has this form: what do I risk, what can I win, how often?

## Auctions

### Second price: bid the truth

The highest bid wins but pays the *second* highest bid. Bid exactly your value. If you bid lower, you may lose something you wanted, at a price you liked. If you bid higher, you may win at a price above your value. Your bid only decides *whether* you win, and not what you pay.

### First price: shade your bid

The highest bid wins and pays its own bid. If you bid your value, you never gain anything. So bid less, and accept that you will sometimes lose.

```text Two bidders, values uniform from 0 to 100. Your value is 60.
Suppose the other person bids half of their value. Their bid is then uniform from 0 to 50.
You bid b:      chance to win = b/50        gain = 60 - b
Average gain    = b(60 - b)/50              highest at b = 30, half your value
So "bid half" is the best answer to "bid half": an equilibrium.
With n bidders: bid (n - 1)/n of your value. Five bidders, value 60: bid 48.
```

$$b(v) = \frac{n-1}{n}\,v$$

**Which auction earns more for the seller?** With these assumptions, the same. For two bidders, both give one third of the maximum on average: $E[\text{second highest value}] = 33.3$, and $E[\text{highest value}]/2 = 33.3$. This is called **revenue equivalence**.

### Common value: the winner's curse

Now everyone bids for the *same* thing, such as a jar of coins, and each has their own estimate. Whoever wins had the *highest* estimate, which is probably too high.

```text A jar holds ₹100. Ten people estimate, each with an error of about ₹20.
Average of all ten estimates         about ₹100
Highest of the ten                   about ₹131      (1.54 standard deviations above)
Bid your own estimate, and winning costs you ₹31 on average.
```

So ask before you bid: "If I win, what does that tell me?" It is the same thought as adverse selection in [Market making](#market-game).

## Games in turns: start from the end

If players move one after another, solve the last move first, then the one before.

### Pirates

Five pirates share 100 coins. The oldest proposes a split. If at least half agree, it happens. Otherwise he is thrown overboard and the next one proposes. Each wants to live first, and then coins.

```text Backwards, from two pirates to five. Pirates are named by age: 1 is the youngest.
2 left:   pirate 2 needs one vote of two: his own.           2 keeps 100, 1 gets 0
3 left:   pirate 3 needs one more vote. Pirate 1 would get 0 later: give him 1.     99, 0, 1
4 left:   pirate 4 needs one more. Pirate 2 would get 0 later: give him 1.          99, 0, 1, 0
5 left:   pirate 5 needs two more. Pirates 3 and 1 would get 0: give each 1.        98, 0, 1, 0, 1
```

### Take-away games

There are 21 stones. Each player takes 1, 2 or 3. Whoever takes the last one wins. Find the **losing positions** from the end: 0 stones, then 4, 8, 12, 16, 20. From 21 you take 1 and leave 20. After that, whatever they take, complete it to 4.

## When the other person is not perfect

Equilibrium protects you. It does not win the most against a weak player.

```text Rock paper scissors against someone who plays rock half the time (paper 1/4, scissors 1/4)
Equilibrium (1/3 each)      average 0
Always paper                wins 1/2, loses 1/4                    average +0.25
But once you always play paper, you can be exploited too. Move a little and watch.
```

In an interview, say both: "In equilibrium I'd do this. Against you, after three rounds of heads, I'd shift a little towards the best answer."

:::say Say it in the interview: any two-player game
"First I'd check whether any choice is dominated. Then whether there is a stable pair, where neither of us wants to change. If not, we have to mix, and I choose my chances so that you're indifferent between your options. That gives me a guaranteed average, whatever you do. If I see that you're not playing that way, I can do better by moving towards the best reply, but then I'm open to being exploited, so I'd move gradually."
:::

## Traps

- **Making yourself indifferent.** You choose your chances so that *they* are indifferent.
- **Assuming a perfect opponent** in "guess two thirds of the average". Real people do not reach zero.
- **Forgetting the information in the other person's move.** Why are they offering this?
- **Confusing the two auctions.** Truth in second price, less than the truth in first price.

## Practice

:::qa [Game theory|1] In a sealed second-price auction your value is 80. You learn that a rival will bid 100. What do you bid?
Still 80. You lose, and that is right: winning would cost 100 for something worth 80.
:::

:::qa [Game theory|1] 100 stones, take 1 to 6 each time, the last stone wins. You go first. What is your first move?
Losing positions are multiples of 7. $100 = 14 \times 7 + 2$, so take 2. After that, complete every move to 7.
:::

:::qa [Game theory|2] We each show 1 or 2 fingers. If the total is odd I pay you the total. If it is even you pay me the total. Is the game fair?
Your payoffs: (1,1) −2, (1,2) +3, (2,1) +3, (2,2) −4. You show 1 with chance $p$: against 1 you get $-2p + 3(1-p) = 3 - 5p$, against 2 you get $3p - 4(1-p) = 7p - 4$. Equal at $p = 7/12$, and the value is $3 - 35/12 = +1/12$. The game is slightly in your favour.
:::

:::qa [Game theory|2] Two people split ₹100. Each secretly names an amount. If the total is at most 100, each gets what they named. Otherwise nobody gets anything. What are the equilibria?
Every pair that adds up to exactly 100 is one: neither can ask for more without losing everything, or for less without giving money away. Also both asking for 100. With so many equilibria, people choose the obvious one, 50 and 50. This is called a **focal point**.
:::

:::qa [Game theory|2] I bet 10 into a pot of 20. How often must you win to call? How often should I be bluffing?
You pay 10 to win 30, so you need $10/40 = 25\%$. For you to be indifferent, a quarter of my bets should be bluffs. The rule gives the same: $\frac{10}{20 + 20} = 25\%$.
:::

:::qa [Game theory|3] Three people in a first-price auction have values uniform from 0 to 1. What does the seller earn on average, and what would a second-price auction earn?
Each bids $\frac23$ of the value. The highest of three values averages $\frac34$, so the seller gets $\frac23 \times \frac34 = \frac12$. In a second-price auction the seller gets the second highest value, which averages $\frac24 = \frac12$. The same, as revenue equivalence says.
:::

:::qa [Game theory|3] You and I each get a private number, uniform from 0 to 1. The higher one wins ₹1 from the other. Before showing, you may say "double", and I may then fold and pay ₹1, or call and play for ₹2. When should you double?
I call only when I win often enough. Calling risks 2 instead of a sure loss of 1, so I need $2w - 2(1-w) \ge -1$, which means a winning chance of at least $\frac14$. If you double with numbers above $a$, I call above $c$, with $\frac{c-a}{1-a} = \frac14$ against your good hands. With only strong doubles I would fold weak hands, so you should add some of your *worst* hands as bluffs, the ones that would lose anyway. The structure to say aloud is: double the best and some of the worst, and simply play the middle.
:::

:::keys Key takeaways
- Remove dominated choices, look for a stable pair, otherwise mix.
- Mix so that the opponent is indifferent.
- Bluffs are $B/(P+2B)$ of your bets. Calls are $P/(P+B)$.
- Second price: bid the truth. First price: $(n-1)/n$ of it.
- If I win, what does that tell me?
:::

## References

1. OphyAI. [Susquehanna interview guide](https://ophyai.com/blog/company-guides/susquehanna-interview-guide). Reports that the firm uses poker and strategy games to teach decisions under uncertainty, and that interviewers grade the reasoning.
2. SciPy. [linprog](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linprog.html). The optimiser used to solve the games above.
