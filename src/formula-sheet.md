eb: Practice · 2 of 3
title: Formula sheet
lead: Everything worth memorising, on one page, with the condition that makes each formula valid. If you cannot say when a formula fails, go back to its page.
meta: One page
---
## Probability

| Idea | Formula | Valid when |
|---|---|---|
| Complement | $P(\text{at least one}) = 1 - P(\text{none})$ | always |
| Union | $P(A \cup B) = P(A) + P(B) - P(AB)$ | always |
| Product | $P(AB) = P(A)P(B \mid A)$ | always; $P(A)P(B)$ only if independent |
| Total probability | $P(A) = \sum_i P(A \mid B_i)P(B_i)$ | the $B_i$ cover everything, without overlap |
| Bayes | $P(H \mid E) = \frac{P(E \mid H)P(H)}{P(E)}$ | $P(E) > 0$ |
| Bayes in odds | new odds = old odds × likelihood ratio | multiply several ratios only if independent given $H$ |
| Collisions | $P \approx 1 - e^{-k^2/2n}$, 50% at $1.18\sqrt n$ | $k$ much smaller than $n$ |

## Expectation and variance

| Idea | Formula |
|---|---|
| Linearity | $E[X+Y] = E[X] + E[Y]$, even if dependent |
| Variance | $E[X^2] - E[X]^2$ |
| Variance of a sum | $\mathrm{Var}(X) + \mathrm{Var}(Y) + 2\mathrm{Cov}(X,Y)$ |
| Correlated average | $\frac{\sigma^2}{n}(1 + (n-1)\rho)$ |
| Tower rule | $E[X] = E[E[X \mid Y]]$ |
| Total variance | $E[\mathrm{Var}(X \mid Y)] + \mathrm{Var}(E[X \mid Y])$ |
| Tail sum, for counts | $E[N] = \sum_{n \ge 0} P(N > n)$ |
| Jensen | $E[g(X)] \ge g(E[X])$ for $g$ curving upward |

## Distributions

| Name | Mean | Variance | Remember |
|---|---|---|---|
| Bernoulli$(p)$ | $p$ | $p(1-p)$ | largest at ½ |
| Binomial$(n,p)$ | $np$ | $np(1-p)$ | independent trials, same $p$ |
| Geometric$(p)$ | $1/p$ | $(1-p)/p^2$ | no memory |
| Poisson$(\lambda)$ | $\lambda$ | $\lambda$ | $P(0) = e^{-\lambda}$ |
| Exponential$(\lambda)$ | $1/\lambda$ | $1/\lambda^2$ | $P(T > t) = e^{-\lambda t}$ |
| Uniform$(a,b)$ | $\frac{a+b}{2}$ | $\frac{(b-a)^2}{12}$ | $k$-th of $n$ on 0 to 1: $\frac{k}{n+1}$ |
| Normal$(\mu,\sigma^2)$ | $\mu$ | $\sigma^2$ | 68, 95, 99.7 |
| Lognormal$(\mu,\sigma^2)$ | $e^{\mu+\sigma^2/2}$ | $(e^{\sigma^2}-1)e^{2\mu+\sigma^2}$ | median $e^\mu$ |
| Beta$(a,b)$ | $\frac{a}{a+b}$ | $\frac{ab}{(a+b)^2(a+b+1)}$ | update: add successes and failures |

**z-values:** 1.28 (90%), 1.645 (95% one-sided), 1.96 (95% two-sided), 2.576 (99% two-sided), 0.84 (80% power).

## Answers worth knowing

| Question | Answer |
|---|---|
| Flips to see HH; HT; HHH | 6; 4; 14 |
| Rolls to see all six faces | 14.7 |
| People who get their own hat back | 1 on average; none with chance $1/e$ |
| Highest of 3 dice | 4.96 |
| Uniforms to exceed a sum of 1 | $e$ |
| Best-candidate problem | skip 37%, succeed 37% |
| Fair ruin from $i$, target $N$ | reach with chance $i/N$, takes $i(N-i)$ steps |
| Drift toward ruin, never caught | $q/p$ per step when $p > q$ |
| Fair odds of the maximum of two normals | mean $1/\sqrt\pi = 0.56$ |

## Inference

| Idea | Formula |
|---|---|
| Standard error | $s/\sqrt n$; proportion $\sqrt{p(1-p)/n}$ |
| Difference | $\sqrt{SE_1^2 + SE_2^2}$, for independent groups |
| Sample size per arm | $16\sigma^2/\delta^2$ (5% two-sided, 80% power) |
| Zero events seen | 95% upper limit $\approx 3/n$ |
| Any false alarm in $m$ tests | $1 - (1-\alpha)^m$; Bonferroni $\alpha/m$ |
| BH | largest $k$ with $p_{(k)} \le kq/m$ |
| Delta method | $SE(g(\bar X)) \approx \lvert g'(\mu)\rvert\,SE(\bar X)$ |
| Combining estimates | weights $1/SE_i^2$; variance $1/\sum(1/SE_i^2)$ |
| MSE | bias² + variance |

## Regression and experiments

| Idea | Formula |
|---|---|
| Slope | $\mathrm{Cov}(x,y)/\mathrm{Var}(x) = r s_y/s_x$ |
| Omitted variable bias | effect of $z$ on $y$ × slope of $z$ on $x$ |
| VIF | $1/(1-R_j^2)$ |
| Logistic | odds multiply by $e^\beta$ per unit |
| CUPED | $Y - \theta(X - \bar X)$, variance × $(1-\rho^2)$ |
| Design effect | $1 + (m-1)\,\mathrm{ICC}$ |
| Effect on compliers | intention-to-treat effect / share moved |
| F ratio (ANOVA) | variation between groups ÷ variation within groups |
| Interaction, 2 by 2 | both − A only − B only + neither |
| Log-link effect | average multiplies by $e^\beta$ per unit |
| UCB score | $\bar x_i + \sqrt{2\ln t/n_i}$ |
| Difference in differences | (treated change) − (control change) |

## Machine learning

| Idea | Formula |
|---|---|
| Precision from rates | $\frac{\pi\,TPR}{\pi\,TPR + (1-\pi)FPR}$ with prevalence $\pi$ |
| AUC | $P(\text{positive scores above negative})$ |
| Threshold by cost | $\frac{C_{FP}}{C_{FP}+C_{FN}}$, calibrated probabilities |
| Cross-entropy | $H(p) + KL(p\|q)$ |
| Kappa | $\frac{p_o - p_e}{1-p_e}$ |
| Chain of steps | $p^k$ |
| Kelly | $p - \frac{1-p}{b}$ |

## Trading

| Quantity | Formula |
|---|---|
| Put-call parity | $C - P = S - Ke^{-rT}$ |
| Call at the money, no interest | $0.4\,S\,\sigma\sqrt T$ |
| One-day volatility | yearly ÷ 16 |
| Sharpe from daily returns | $16 \times \frac{\text{mean}}{\text{sd}}$ |
| Error of a Sharpe ratio | $1/\sqrt{\text{years}}$ |
| Quality of many bets | $IC \times \sqrt{\text{independent bets}}$ |
| Best weights | $w \propto \Sigma^{-1}\mu$ |
| Fair walk, $+a$ before $-b$ | chance $\frac{b}{a+b}$, average time $ab$ |
| Highest point of a path | $P(\max \ge a) = 2P(W_t \ge a)$ |
| First-price auction | bid $\frac{n-1}{n}$ of your value |
| Bluffs, as a share of bets | $\frac{B}{P + 2B}$ |

## Quick mental checks

- $1/\sqrt n$ is the margin of a poll near 50%.
- $(1 - 1/n)^n \approx 0.37$.
- $0.95^{10} \approx 0.60$, $0.99^{100} \approx 0.37$.
- Four times the data halves the error.
- Doubling time in periods: 72 divided by the percent growth.
