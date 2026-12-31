eb: Trading firms · 6 of 12
title: Options and prices without free money
lead: Many top firms are option market makers. You need less than you fear: what an option pays, why some prices are impossible, a one-step tree, and what the Greeks mean for a person holding the position.
meta: Runnable: bs.py, hedge.py | No finance knowledge assumed
---
## The question behind this page

"I roll two dice. You may buy the right to receive the sum minus 7, if that is positive. What is it worth?" You have just been asked to price an option, and no finance was needed. The answer is an expected value: ₹0.97.

Jane Street says that no finance knowledge is needed [[1]]. For firms that mainly trade options, this page is worth an evening.

## What an option is

A **call** is the right to *buy* something at a fixed price, the **strike**. A **put** is the right to *sell* at the strike. You use the right only if it helps you.

```text Strike 100. What each is worth on the last day.
Stock ends at      Call pays           Put pays
80                 0                   20
100                0                   0
130                30                  0
Formula            max(S - 100, 0)     max(100 - S, 0)
```

People buy calls to gain from a rise with a limited loss, and puts as insurance against a fall. The price you pay is the **premium**.

```text The dice option, worked out
Sum      Pays (sum - 7)     Chance
8        1                  5/36
9        2                  4/36
10       3                  3/36
11       4                  2/36
12       5                  1/36
Value    (5 + 8 + 9 + 8 + 5)/36 = 35/36 = 0.97
```

**An important lesson:** the average sum is 7, so the sum minus 7 is worth 0 on average. The *option* is worth 0.97, because it cuts away the bad half. More spread means more value. With three dice and a strike of 10.5, the option is worth more, although the average gain is still zero.

## No free money

**Arbitrage** is a profit without risk. Real markets leave almost none, so prices must be consistent. Many interview questions only ask you to find an inconsistency.

### Put-call parity

Hold one call, and sell one put with the same strike $K$. If the stock ends above $K$, you use the call and pay $K$. If it ends below, the put is used against you and you pay $K$. Either way you pay $K$ and own the stock.

$$C - P = S - K e^{-rT}$$

```text Example: interest zero, stock 100, strike 100, call 8, put 5
Parity says C - P = 100 - 100 = 0.     The market says 8 - 5 = 3. The call is too expensive.
Sell the call +8, buy the put -5, buy the stock -100       today:  -97
At the end, whatever happens, you hand over the stock for 100      +100
Profit 3, with no risk.
```

### Limits you should be able to explain

- A call is never worth more than the stock. Owning the stock is better than the right to buy it.
- A call is never worth less than $S - Ke^{-rT}$, and never less than zero.
- A call with a *lower* strike is worth at least as much.
- More time never hurts an option that can be used at any moment.
- The price is **convex** in the strike: the 100-call costs at most the average of the 90-call and the 110-call.

```text Free money from convexity
Calls: strike 90 costs 14, strike 100 costs 10, strike 110 costs 5
Average of the outer two: 9.5, less than 10.  Buy one 90 and one 110, sell two 100s:   -14 - 5 + 20 = +1
At the end:  S = 90 -> 0      S = 100 -> 10      S = 110 -> 20 - 20 = 0      S = 130 -> 40 + 20 - 60 = 0
You received 1, and can never lose anything. This position is called a butterfly.
```

## Pricing with one step

A stock is at 100. Tomorrow it will be 120 or 90. Interest is zero. What is a call with strike 100 worth?

:::walk
1. **Copy the option with stock and cash.** The call pays 20 or 0. The stock differs by 30 between the two cases, and the call by 20. So hold $\frac{20}{30} = \frac23$ of a share.
2. **Find the cash.** In the low case, 2/3 of a share is worth 60, and the call pays 0. So borrow 60.
3. **Cost today:** $\frac23 \times 100 - 60 = 6.67$. The copy pays the same as the call in both cases, so the call costs 6.67.
4. **Notice** what was never used: the chance that the stock goes up.
:::

That last point surprises everyone. If the call cost 8, you could sell it, buy the copy for 6.67, and keep 1.33 for certain. Opinions about the direction do not matter, because they are already in the stock price.

**The shortcut.** Find the chance $q$ that makes the stock itself a fair bet: $120q + 90(1-q) = 100$, so $q = \frac13$. Then take the average: $\frac13 \times 20 = 6.67$. This $q$ is the **risk-neutral probability**. It is a calculating tool, and not a forecast.

## Black-Scholes, in words

Cut time into many tiny steps, and use the same idea at each one. The result is the **Black-Scholes formula**:

$$C = S\,\Phi(d_1) - K e^{-rT}\,\Phi(d_2)$$

$$d_1 = \frac{\ln(S/K) + (r + \sigma^2/2)T}{\sigma\sqrt T}, \qquad d_2 = d_1 - \sigma\sqrt T$$

Read it as "what I get, minus what I pay". $\Phi(d_2)$ is the risk-neutral chance that the option is used. $\sigma$ is the **volatility**: the yearly standard deviation of the return. All other inputs can be observed, so an option price is really an opinion about volatility.

```text The one approximation to remember
For a strike equal to today's price, and no interest:   C = 0.4 x S x sigma x sqrt(T)
Stock 100, volatility 20%, three months:                0.4 x 100 x 0.20 x 0.5 = 4.0
(0.4 is 1/sqrt(2 pi): half of the average size of a normal value)
Volatility for one day: yearly divided by 16.           20% a year is 1.25% a day
```

```python bs.py
import numpy as np
from scipy.stats import norm
def bs(S, K, T, vol, r=0.0, kind="call"):
    d1 = (np.log(S / K) + (r + vol**2 / 2) * T) / (vol * np.sqrt(T)); d2 = d1 - vol * np.sqrt(T); s = 1 if kind == "call" else -1
    return s * (S * norm.cdf(s * d1) - K * np.exp(-r * T) * norm.cdf(s * d2))
S, T, vol = 100, 0.25, 0.20
print("exact", round(bs(S, 100, T, vol), 3), "  shortcut", 0.4 * S * vol * T**0.5)
print("parity check, C - P for strike 95:", round(bs(S, 95, T, vol) - bs(S, 95, T, vol, kind='put'), 3))

# the same price as an average over simulated final prices
rng = np.random.default_rng(193); z = rng.normal(size=2_000_000)
end = S * np.exp(-vol**2 / 2 * T + vol * T**0.5 * z)
print("simulation", round(np.maximum(end - 100, 0).mean(), 3))
h = 0.01
print("strike   price   delta   gamma    vega(1 point)   theta(1 day)")
for K in (90, 100, 110):
    p = bs(S, K, T, vol); d = (bs(S + h, K, T, vol) - bs(S - h, K, T, vol)) / (2 * h); g = (bs(S + h, K, T, vol) - 2 * p + bs(S - h, K, T, vol)) / h**2
    print(f"{K:6} {p:7.2f} {d:7.2f} {g:7.3f} {bs(S, K, T, vol + .01) - p:12.3f} {bs(S, K, T - 1/365, vol) - p:15.3f}")
```

## The Greeks: what can hurt you

Each one answers "what happens to my position if only this changes?".

| Greek | If this moves | A buyer of options | In words |
|---|---|---|---|
| **Delta** | the stock, by 1 | call plus, put minus | How many shares you behave like. Also roughly the chance of being used |
| **Gamma** | the stock, a lot | gains | How fast delta changes. Highest near the strike, close to the end |
| **Vega** | volatility, by 1 point | gains | More spread, more value |
| **Theta** | time, by one day | loses | What you pay each day for owning the option |

### Delta hedging, with a story

You buy a call and sell delta shares against it. Now small moves do not matter. What is left?

```text One day in the life of a hedged option (strike 100, 3 months, volatility 20%)
Delta 0.52, gamma 0.04, theta about -0.022 a day
Stock +1.25 (a normal day):      gamma gain = 1/2 x 0.04 x 1.25² = 0.031      minus 0.022 = +0.009
Stock +0.20 (a quiet day):       gamma gain = 0.001                           minus 0.022 = -0.021
Stock -3.00 (a wild day):        gamma gain = 0.180                           minus 0.022 = +0.158
```

The direction did not matter. You win on days that move more than expected, and lose on quiet days. So a hedged option is **a bet on how much the stock will move, against how much the price said it would**. This is what an options market maker manages all day.

```python hedge.py
import numpy as np
from bs import bs
from scipy.stats import norm
rng = np.random.default_rng(197); n, days, T, implied = 20_000, 63, 0.25, 0.20
print("\nBuy a 3-month call at 20% volatility, hedge every day. Average profit, and its spread:")
for real in (0.15, 0.20, 0.25):
    S = np.full(n, 100.0); cash = np.full(n, -bs(100, 100, T, implied)); pos = np.zeros(n); dt = T / days
    for i in range(days):
        left = T - i * dt; d = norm.cdf((np.log(S / 100) + implied**2 / 2 * left) / (implied * np.sqrt(left)))
        cash += (d - pos) * S; pos = d                                   # hold minus delta shares
        S *= np.exp(-real**2 / 2 * dt + real * np.sqrt(dt) * rng.normal(size=n))
    pnl = cash - pos * S + np.maximum(S - 100, 0)
    print(f"  the stock really moves at {real:.0%}: {pnl.mean():+.2f}  (sd {pnl.std():.2f})    vega x difference = {(bs(100, 100, T, real) - bs(100, 100, T, implied)):+.2f}")
```

(The program first prints the lines of `bs.py`, because it imports it.) The average profit is almost exactly the price difference between the two volatilities. You do not need to know where the stock goes.

## What the formula gets wrong

Black-Scholes assumes one constant volatility, smooth prices and free, continuous hedging. Real prices jump, and falls are larger than rises. So options with low strikes cost more than the formula says. If you put market prices into the formula and solve for $\sigma$, you get a different answer for each strike. That curve is the **volatility smile**, or skew. Traders use the formula as a language: they quote volatility, and know that it is not the truth.

:::say Say it in the interview: "what is an option worth, and why does it not depend on where the stock is going?"
"It's worth the cost of copying it. At each moment I can hold a certain number of shares and some cash, so that my position moves like the option. If the option cost more than the copy, I'd sell it and buy the copy, and keep the difference without risk. The expected direction of the stock affects both sides equally, so it cancels. What doesn't cancel is how much the stock moves, because that decides how much my rebalancing gains. So the price depends on volatility."
:::

## Traps

- **Pricing with real probabilities.** For the one-step tree, "60% chance of going up" is a distraction.
- **Saying that a call rises whenever the stock rises.** Time passing or a fall in volatility can win.
- **Forgetting that American options can be used early.** For a call on a stock without dividends this never helps. For a put it can.
- **Quoting the formula without a check.** For a very high volatility the call approaches $S$. For zero volatility it is $\max(S - Ke^{-rT}, 0)$.

## Practice

:::qa [Options|1] I roll one die. You may buy the right to receive the result minus 4, if positive. What is it worth?
Pays 1 for a five and 2 for a six: $3/6 =$ ₹0.50.
:::

:::qa [Options|1] Which is worth more: a call on a calm stock, or a call on a wild one, with the same price, strike and date?
The wild one. Your loss is limited to nothing at the end, and your gain is not limited. A wider spread only makes the good side better.
:::

:::qa [Options|2] A stock is at 100 and will be 110 or 80 tomorrow. Interest is zero. Price a put with strike 100, and say how you would hedge it if you sold it.
$110q + 80(1-q) = 100$, so $q = 2/3$. The put pays 20 in the low case: $\frac13 \times 20 = 6.67$. The put changes by $-20$ when the stock changes by $+30$, so its delta is $-2/3$. If you sold it, you are long in effect, so sell 2/3 of a share.
:::

:::qa [Options|2] A contract pays ₹1 if the stock ends above 100 and nothing otherwise. How do you copy it with calls?
Buy a call with strike 99.5, sell one with strike 100.5. Between them the payoff climbs from 0 to 1. Use many options with closer strikes for a sharper step: $\frac{C(K) - C(K + h)}{h}$. So its price is minus the slope of the call price in the strike.
:::

:::qa [Options|2] Volatility is 32% a year. Roughly how much does the stock move on a normal day? What is a straddle (one call and one put, strike 100, stock 100) worth for one month?
$32/16 = 2\%$ a day is one standard deviation. The average size is about 0.8 of that, 1.6%. The straddle is two options at the money: $0.8 \times 100 \times 0.32 \times \sqrt{1/12} = 7.4$.
:::

:::qa [Options|3] Why should you never use an American call early if the stock pays no dividend?
If you use it now, you get $S - K$. If you sell it, you get at least $S - Ke^{-rT}$, which is more. In words: by waiting you keep the money $K$ and its interest, and you keep the protection if the stock falls. If you think that the stock will fall, sell the option.
:::

:::qa [Options|3] You are long gamma and it is Friday afternoon. Nothing is expected to happen until Monday. What is your concern?
You pay for time. Your options lose value over the weekend while the stock cannot move, so there are no moves to gain from. Everyone knows this, so prices are already lower on Friday afternoon. The question tests that you connect theta with gamma: you are paid for movement, and pay for waiting.
:::

:::qa [Options|3] A stock is at 100, with no interest. A contract pays ₹100 the first time the stock touches 200, if it ever does. What is it worth?
₹50. Buy half a share for 50. If the stock touches 200, the half share is worth 100, and you pay. If it never does, you keep the share, which is worth at least zero. So the contract is worth at most 50. For a price that moves without jumps and goes to 0 if it never reaches 200, it is exactly 50. This is gambler's ruin again: $100/200$.
:::

:::keys Key takeaways
- An option cuts away the bad side, so more spread means more value.
- Price by copying, not by forecasting. Parity: $C - P = S - Ke^{-rT}$.
- At the money: $0.4\,S\,\sigma\sqrt T$. A day is a year divided by 16.
- A hedged option is a bet on how much, not on which way.
:::

## References

1. Jane Street. [Trading interviews](https://janestreet.com/trading-interviews). States that prior finance knowledge is not required for its trading interviews.
2. techinterview.org. [SIG interview guide](https://www.techinterview.org/companies/sig-susquehanna-interview-guide/). Describes option theory as part of the firm's training for new traders, after they join.
