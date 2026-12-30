eb: Probability · 2 of 8
title: Conditional probability and Bayes
lead: Bayes' rule is the most asked idea in statistics interviews. This page teaches it with counts first, then the odds form that lets you update in your head, then the places where intuition fails: base rates, Monty Hall, and the exact wording of what you were told.
meta: Runnable: spam_update.py | 2 simulators
---
## The question behind this page

A fraud model catches 95% of fraudulent orders and wrongly flags 5% of honest ones. One order in 100 is fraudulent. An order is flagged. What is the chance it is fraud?

Most people say 95%. The answer is 16%. A team that expects 95% will build an auto-block feature and lose thousands of honest customers.

## Conditional probability means shrinking the world

$P(A \mid B)$ is the probability of $A$ once you know that $B$ happened. You throw away every outcome where $B$ did not happen, and ask what share of the rest has $A$:

$$P(A \mid B) = \frac{P(A \text{ and } B)}{P(B)}$$

## Bayes' rule with counts

The most reliable way to solve these, on paper or aloud, is to imagine a round number of cases and count.

:::walk
1. **Imagine 10,000 orders.** 1% are fraud: 100 fraud, 9,900 honest.
2. **Apply the detection rate to the fraud.** 95% of 100 are flagged: 95 true alarms.
3. **Apply the false alarm rate to the honest.** 5% of 9,900 are flagged: 495 false alarms.
4. **Look only at the flagged.** 95 + 495 = 590 orders.
5. **Take the share.** 95 / 590 = 16.1%.
:::

:::flow The same calculation as a tree. Only the two flagged boxes matter for the answer.
n a bx 20 95 140 56 | 10,000 orders | | Start from a round number so every later count is easy to say aloud.
n b r 230 30 150 56 | Fraud | 100 orders | The prior: 1% of orders, before you see any flag. Also called the base rate.
n c b 230 160 150 56 | Honest | 9,900 orders | The other 99%. This group is so large that even a small error rate produces many false alarms.
n d r 460 5 260 48 | Flagged: 95 | true alarms | 95% of 100. This rate is called sensitivity or recall.
n e g 460 62 260 48 | Missed: 5 | | The remaining 5%: false negatives.
n f a 460 135 260 48 | Flagged: 495 | false alarms | 5% of 9,900. More than five times the true alarms.
n g g 460 192 260 48 | Passed: 9,405 | | Honest orders that go through.
e a b 1%
e a c 99%
e b d
e b e
e c f
e c g
:::

As a formula, this is the same arithmetic:

$$P(F \mid \text{flag}) = \frac{P(\text{flag} \mid F)\,P(F)}{P(\text{flag} \mid F)\,P(F) + P(\text{flag} \mid \bar F)\,P(\bar F)} = \frac{0.95 \times 0.01}{0.95 \times 0.01 + 0.05 \times 0.99} = 0.161$$

The bottom line uses the **law of total probability**: the chance of a flag is the sum over every way a flag can arise.

:::sim bayesSim | Simulator · Who is behind the alarm? | per 10,000 people
:::

Set the prior to 50% and the answer becomes 95%. That is the only case in which "the test is 95% accurate" and "you are 95% likely to have it" agree here.

## The odds form: Bayes in your head

**Odds** compare the chance for and against: a probability of 1% is odds of 1 to 99. In odds, Bayes' rule is one multiplication:

$$\underbrace{\frac{P(H \mid E)}{P(\bar H \mid E)}}_{\text{new odds}} = \underbrace{\frac{P(H)}{P(\bar H)}}_{\text{old odds}} \times \underbrace{\frac{P(E \mid H)}{P(E \mid \bar H)}}_{\text{likelihood ratio}}$$

The **likelihood ratio** says how many times more often you see this evidence when the hypothesis is true than when it is false.

```text Example: the fraud order, then a second signal
Prior odds                        1 : 99
Flag, ratio 0.95 / 0.05 = 19      19 : 99            ->  19/118  = 16.1%
Address mismatch, ratio 6         19 x 6 : 99        -> 114/213  = 53.5%
New device, ratio 4               114 x 4 : 99       -> 456/555  = 82.2%
```

Each independent signal multiplies the odds. This is exactly what a naive Bayes classifier does, and taking logarithms turns the products into the sums you see in logistic regression.

```python spam_update.py
from math import log, exp

prior = 0.20                                   # share of mail that is spam
#            P(word|spam)  P(word|ham)
words = {"invoice":  (0.10, 0.08),
         "winner":   (0.12, 0.004),
         "meeting":  (0.02, 0.15)}

def posterior(seen, prior):
    log_odds = log(prior / (1 - prior))
    for w in seen:
        s, h = words[w]
        log_odds += log(s / h)
        p = 1 / (1 + exp(-log_odds))
        print(f"   after {w!r:10} ratio {s/h:5.2f}   P(spam) = {p:.3f}")
    return p

print("mail 1"); posterior(["invoice", "winner"], prior)
print("mail 2"); posterior(["winner", "meeting"], prior)
```

"Invoice" hardly moves the estimate because it is about as common in both kinds of mail. Evidence is only as strong as its ratio.

:::warn The assumption that breaks naive Bayes
Multiplying ratios assumes the signals are independent *once you know the class*. If "address mismatch" and "new device" both happen when people travel, multiplying counts the same evidence twice and gives an overconfident answer. Say this before the interviewer asks.
:::

## The wording changes the answer

What matters is not only the fact you learned but **how you came to learn it**.

```text Example: a family has two children
Told "the older child is a girl"
   Remaining: GG, GB                    P(both girls) = 1/2
Told "at least one is a girl"
   Remaining: GG, GB, BG                P(both girls) = 1/3
You meet one of the children at random, and she is a girl
   GG shows a girl always; GB and BG only half the time
   (1/4) / (1/4 + 1/8 + 1/8)            P(both girls) = 1/2
```

The second and third versions sound alike. In the third, meeting a girl is itself more likely in a two-girl family, and that shifts the answer. If a question is ambiguous, say which version you are solving.

### Monty Hall

You pick one of three doors. The host, who knows where the car is, opens another door with a goat and offers a switch. Switching wins 2/3 of the time.

The cleanest explanation: your first pick is right 1/3 of the time and nothing the host does changes that, because he can always show you a goat. The other 2/3 now sits on the single remaining door.

:::sim montySim | Simulator · Stay or switch | the host's knowledge matters
:::

The follow-up is "what if the host opens a door at random and it happens to show a goat?" Then switching gives 1/2. Choose that option in the simulator. A random host would sometimes have revealed the car, so seeing a goat is evidence that your own door is good.

## Independence, and conditional independence

- **Independent**: $P(A \mid B) = P(A)$. Knowing $B$ changes nothing.
- **Conditionally independent given $C$**: once you know $C$, $B$ adds nothing about $A$.

Neither implies the other, and interviewers like both directions.

```text Examples in each direction
Dependent, but conditionally independent
   A coin is either fair or two-headed, and you do not know which.
   Flip 1 and flip 2 are dependent: a head makes the two-headed coin more likely.
   Once you know which coin it is, the flips are independent.

Independent, but conditionally dependent
   A page alert fires if the database fails OR the network fails, independently.
   You know the alert fired. If the database is fine, the network must be down.
   Conditioning on a shared effect created the dependence ("explaining away").
```

The second pattern is the cause of Berkson's paradox on the [Sampling](#sampling) page and of collider bias on the [Causal inference](#causal) page.

:::say Say it in the interview: "explain Bayes' theorem to a non-technical person"
"It is a rule for changing your mind by the right amount. You start with how likely something was before the evidence, and you scale that by how much more often you would see this evidence if it were true than if it were false. If a rare disease affects 1 in 1,000 people and a test has a 5% false alarm rate, then out of 1,000 people about 50 healthy ones and 1 sick one test positive. So a positive result means about a 2% chance, not 95%. Strong evidence can still leave you unsure when the thing was rare to begin with."
:::

## Worked by hand

### Start from a table of counts

Any conditional probability question about two yes/no facts can be put in a 2 by 2 table. Here are 1,000 customers.

| | Used a coupon | No coupon | Total |
|---|---|---|---|
| **Returned the item** | 30 | 50 | 80 |
| **Kept the item** | 170 | 750 | 920 |
| **Total** | 200 | 800 | 1,000 |

```text Reading the same table four ways
P(return)                 all returns / everyone              80 / 1000  = 8%
P(return and coupon)      one cell / everyone                 30 / 1000  = 3%
P(return | coupon)        look only at the coupon column      30 / 200   = 15%
P(coupon | return)        look only at the return row         30 / 80    = 37.5%
```

The word after "given" tells you which row or column to keep. It becomes the bottom of the fraction. The last two answers use the same 30 people and differ only in the bottom.

**Are they independent?** If they were, the return rate would be the same with and without a coupon. It is 15% against 6.25% (50/800), so they are not.

### The chain rule: several steps in a row

To get the probability that several things all happen, go one at a time, updating what is left:

$$P(A, B, C) = P(A)\,P(B \mid A)\,P(C \mid A, B)$$

```text Example: three hearts in a row from a deck
First heart     13/52         13 hearts in 52 cards
Second heart    12/51         one heart and one card fewer
Third heart     11/50
Product         0.25 x 0.2353 x 0.22 = 1.29%
```

A language model writes a sentence in exactly this way: the probability of the sentence is the product of each word's probability given the words before it.

### Total probability: add up the routes

If something can happen by several routes, find the chance of each route and add.

```text Example: what share of all deliveries are late?
Route           Share of orders     Late on this route     Share x late
Own drivers          50%                  4%                  2.0%
Partner A            30%                 10%                  3.0%
Partner B            20%                 15%                  3.0%
                                              Total late      8.0%

Turn it around with Bayes: a delivery was late. Was it Partner B?
3.0 / 8.0 = 37.5%, although Partner B carries only 20% of orders.
```

You add the routes to get the bottom of the fraction, and take the route you care about for the top. Every Bayes problem follows these two moves.

## Going deeper

### Why the odds form works

Write Bayes' rule for $H$ and again for not-$H$, then divide. Both have the same $P(E)$ underneath, so it cancels:

$$\frac{P(H \mid E)}{P(\bar H \mid E)} = \frac{P(E \mid H)P(H)/P(E)}{P(E \mid \bar H)P(\bar H)/P(E)} = \frac{P(H)}{P(\bar H)}\cdot\frac{P(E \mid H)}{P(E \mid \bar H)}$$

That is the practical gain: you never need $P(E)$, usually the hardest part to estimate.

### Several hypotheses at once

With more than two explanations, make a table: prior × likelihood, then divide by the total.

```text Example: an outage has three possible causes
Cause          Prior    P(this error log | cause)    Product     Posterior
Bad deploy      0.50            0.10                  0.050        29%
Database        0.30            0.30                  0.090        53%
Network         0.20            0.15                  0.030        18%
                                             Total    0.170
The deploy was the best guess before reading the log. The database is now.
```

### What a correlated second test is really worth

Treating two tests as independent is the most expensive mistake in applied Bayes. Suppose a test errs on 5% of healthy people, but half of those errors come from a lasting condition, so the error repeats when you retest.

```text Example: the second positive, 1% prior, 95% sensitivity
If errors were independent
   Healthy, both positive    0.05 x 0.05                      = 0.0025
   Sick, both positive       0.95 x 0.95                      = 0.9025
   Odds 1:99 x 361           -> 361 : 99                      = 78%

If half of false alarms repeat every time
   A healthy person: 2.5% always test positive. The other 97.5% err at 2.56% each time,
   which keeps the overall rate at 5%.
   Both positive             0.025 + 0.975 x 0.0256²          = 0.0256
   Ratio 0.9025 / 0.0256 = 35    -> 35 : 99                   = 26%
```

The same two positives mean 78% or 26%, depending on an assumption that few people state. The equivalent in ML: two models trained on the same data that agree are not two independent opinions.

### How much is a piece of evidence worth?

Taking the logarithm of the likelihood ratio gives the **weight of evidence**, which adds up instead of multiplying. In bits (log base 2), a ratio of 2 is one bit. To move a 1-in-1,000 prior to even odds takes about 10 bits, for example ten independent clues that are each twice as likely under the hypothesis. Logistic regression coefficients are weights of evidence, in natural-log units.

## Traps

- **Swapping the condition.** $P(\text{flag} \mid \text{fraud})$ is a property of the model. $P(\text{fraud} \mid \text{flag})$ is what the operations team needs. Mixing them up is called the prosecutor's fallacy.
- **Ignoring where the prior comes from.** The base rate among all orders is not the base rate among orders a customer has disputed.
- **Treating repeat tests as independent.** A second run of the same test on the same sample often repeats the same error.
- **Expecting precision to transfer.** A model with 80% precision in a balanced test set can have 10% precision in production where positives are rare.

## Practice

:::qa [Bayes|1] A disease affects 1 in 1,000. A test has 99% sensitivity and 99% specificity. You test positive. What is the chance you have it?
Out of 100,000 people: 100 are sick and 99 test positive; 99,900 are healthy and 999 test positive. $99 / (99 + 999) = 9.0\%$. If a second, truly independent test is also positive, multiply the odds by 99 again: $99 \times 99 : 999$, so about 91%.
:::

:::qa [Bayes|1] Two factories make a part. A makes 60% with 2% defects, B makes 40% with 5% defects. A part is defective. Which factory probably made it?
Weights: A gives $0.6 \times 0.02 = 0.012$, B gives $0.4 \times 0.05 = 0.020$. $P(B \mid \text{defect}) = 0.020 / 0.032 = 62.5\%$. The smaller factory is the likelier source.
:::

:::qa [Bayes|2] There are 1,000 coins. One has two heads. You pick one at random, flip it 10 times and see 10 heads. What is the chance it is the two-headed coin? What is the chance the next flip is heads?
Prior odds 1 : 999. The likelihood ratio is $1 / (1/2)^{10} = 1024$. Posterior odds 1024 : 999, so 50.6%. For the next flip, average over the two cases: $0.506 \times 1 + 0.494 \times 0.5 = 0.753$.
:::

:::qa [Bayes|2] It rains on 30% of days. Three friends in Seattle each tell the truth with probability 2/3, independently. All three say it is raining. What is the probability of rain?
Prior odds $0.3 : 0.7 = 3 : 7$. Each "yes" has ratio $(2/3)/(1/3) = 2$, so three of them give 8. Posterior odds $24 : 7$, or $24/31 = 77\%$. If the interviewer gives no prior, say so and pick one. With 50% it would be 8/9.
:::

:::qa [Bayes|2] You have two cards: one is red on both sides, one is red on one side and blue on the other. You draw a card and see a red side. What is the chance the other side is red?
2/3, not 1/2. Count **sides**, not cards. There are three red sides, all equally likely to be the one you see, and two of them belong to the red-red card.
:::

:::qa [Bayes|3] An urn has either 1 red and 9 black balls, or 9 red and 1 black, equally likely. You draw with replacement and want to be 99% sure which urn it is. How many draws do you need?
Each red multiplies the odds by 9 and each black divides by 9, so only the **difference** between reds and blacks matters. You need odds of 99:1, and $9^2 = 81$ is short while $9^3 = 729$ is enough. So stop when the difference is 3. In the red-heavy urn the difference grows by $0.9 - 0.1 = 0.8$ per draw on average, so this takes about $3 / 0.8 \approx 3.75$ draws. This is Wald's sequential probability ratio test, the basis of many sequential A/B tests.
:::

:::keys Key takeaways
- Use counts of 10,000 when explaining, and odds times ratio when calculating.
- When the thing is rare, false alarms from the large healthy group dominate.
- How you got the information matters as much as what it says.
- Multiplying evidence needs independence given the hypothesis.
:::

## References

1. Blitzstein and Hwang. [Introduction to Probability](http://probabilitybook.net). Chapter 2, "Conditional probability", covers Monty Hall, the two-children problem and conditional independence in detail.
