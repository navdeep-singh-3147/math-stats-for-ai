eb: Trading firms · 1 of 12
title: How trading firms interview
lead: Trading firms ask fewer topics than big tech, go deeper, and watch how you behave when you are wrong. This page shows what each round tests, what is known about each firm, and an eight-week plan through this section.
meta: Start here for trading roles | Self-check included
---
## The question behind this page

You can explain a p-value and design an A/B test. Then a trader says: "I flip three coins. Make me a market on the number of heads. I buy. What now?" Nothing in a data science interview prepares you for that. This section does.

## Three jobs, three interviews

Find out which one you are applying for. The preparation is different.

| Role | What the job is | What they test most |
|---|---|---|
| **Trader** | Quotes prices and manages risk through the day | Fast arithmetic, expected value, betting and market-making games, staying calm |
| **Researcher** | Finds patterns that predict prices, and proves that they are real | Probability, regression, linear algebra, research judgement, Python |
| **Developer** | Builds the systems, often in C++ | Algorithms, systems, speed. Light probability |

If you come from data science or machine learning, **researcher** is the nearest door. Your modelling work counts. The gaps are usually probability at speed, linear algebra, and the habit of distrusting your own backtest.

## The usual path

:::flow A typical process. Rounds differ by firm and by year. Click a box.
n a bx 15 110 120 60 | Application | CV | Some firms send the first test before anybody reads the CV.
n b a 185 110 140 60 | Online test | speed | Arithmetic, sequences, probability or coding. Most people are cut here.
n c b 375 20 160 60 | Trader phone round | probability, EV | One long question with follow-ups. Talk all the time.
n d b 375 200 160 60 | Researcher phone round | stats, coding | Regression, probability and a short program.
n e t 590 20 160 60 | Final: games | betting, markets | You play against a trader, with chips and hidden information.
n f t 590 200 160 60 | Final: research | case, projects | How would you test this signal? Defend a past project in detail.
e a b
e b c
e b d
e c e
e d f
:::

1. **Online test.** It measures speed and accuracy. Practise with a clock: see [Mental maths](#mental-math).
2. **Phone rounds.** One question grows harder step by step. A wrong first answer is fine if you find the mistake yourself.
3. **Final round.** Four to six conversations. Traders play games. Researchers discuss data, code and past work.

## What is known about each firm

Most of this comes from candidates, not from the firms. Treat it as a guide to emphasis and ask your recruiter for the current format.

| Firm | Reported emphasis | Study here |
|---|---|---|
| **Jane Street** | The firm says that no finance knowledge is needed, that advanced college maths is not, and that the interview is closer to a conversation than a quiz. Final rounds may include coding and data analysis [[1]]. Interviewers are said to change the assumptions halfway through [[2]] | [Betting](#quant-games), [Market making](#market-game), [Hard problems](#quant-hard) |
| **Optiver** | Timed online tests: 80 sums in 8 minutes, number sequences, probability, and newer modules on intervals and order books [[3]]. Then market-making games [[4]] | [Mental maths](#mental-math), [Market making](#market-game), [Options](#options) |
| **SIG** | Expected value, game theory, and decisions under uncertainty. The firm teaches new traders with poker, but poker itself is not the test [[5]] | [Game theory](#game-theory), [Betting](#quant-games) |
| **Citadel, Citadel Securities** | Probability, linear regression, linear algebra and a medium to hard coding problem [[2]] | [Linear algebra](#linear-algebra), [Regression](#regression), [Coding](#quant-coding) |
| **Two Sigma** | Statistics, machine learning, Python and SQL. Asks how you would check a signal built from a noisy source [[2]] | [Signals](#alpha-research), [ML statistics](#ml-stats) |
| **D. E. Shaw** | Probability and statistics first. Follow-ups on false discoveries and on t-statistics spoiled by autocorrelation [[2]] | [Signals](#alpha-research), [Testing](#testing), [Time series](#time-series) |
| **HRT** | Coding from the first test onwards, together with statistics and probability [[6]] | [Coding](#quant-coding), [Hard problems](#quant-hard) |
| **Jump** | Probability, statistics, linear algebra, and data work in Python [[7]] | [Linear algebra](#linear-algebra), [Signals](#alpha-research) |
| **Graviton** (Gurugram) | Probability, counting and game-theory puzzles with follow-ups for the quant track [[8]] | [Puzzles](#puzzles), [Hard problems](#quant-hard) |

:::note If you are in India
Several global firms have offices there. One 2026 list puts Optiver and HRT in Mumbai and Citadel Securities in Gurugram, and Tower Research has long had Indian offices [[9]]. IMC has advertised an experienced quantitative researcher role in Mumbai [[10]]. Local firms such as Graviton recruit there too. Check each firm's own careers page, because openings change every month.
:::

## What they score, besides the answer

1. **Do you say what you assume?** "I'll take the dice as fair and independent."
2. **Can you get a rough answer quickly?** "It is a bit above 3.5. Let me work it out."
3. **Do you check?** "At p = 0 this gives 0, which makes sense."
4. **Do you change your mind when the facts change?** Quickly, by a sensible amount, and without embarrassment.
5. **Can you work with someone?** A hint is part of the game. Take it, say what it tells you, and go on.

```text The same question, two candidates
Question: "What is the expected larger value of two dice?"

Weak      (90 seconds of silence)  "4.47."
Strong    "It must be between 3.5 and 6, and I'd guess about 4.5. The larger is at most k when
          both are: (k/6)². So the mean is 6 minus the sum of (k/6)² for k = 1 to 5.
          That is 6 - 55/36 = 4.47, close to my guess."
Both are correct. Only one can be trusted with a problem that nobody has solved yet.
```

## Are you ready? A ten-question check

Give yourself 20 minutes, without a calculator. Then open the answers.

:::qa 1. What is 17 × 23?
$20^2 - 3^2 = 391$. If this took more than 6 seconds, start with [Mental maths](#mental-math).
:::

:::qa 2. What comes next: 2, 6, 12, 20, 30?
42. The gaps are 4, 6, 8, 10, 12. It is also $n(n+1)$.
:::

:::qa 3. I flip four coins and pay ₹10 if there are exactly two heads. Fair price?
$6/16 \times 10 =$ ₹3.75.
:::

:::qa 4. You quote 6.8 at 7.2 on the sum of two dice, and I buy at 7.2. What do you do next?
Move up, for two reasons: I may know something, and you are now short. See [Market making](#market-game).
:::

:::qa 5. A fair random walk starts at 0. What is the chance of reaching +4 before −6?
$6/10 = 60\%$. If you did not see it at once, read [Processes](#processes).
:::

:::qa 6. Two bidders have private values that are uniform from 0 to 100. The highest bid wins and pays its own bid. Your value is 60. What do you bid?
30: half your value. See [Game theory](#game-theory).
:::

:::qa 7. A stock is at 100. A call with strike 100 costs 8, and a put with strike 100 costs 5. Interest is zero. Is there free money?
Yes. With zero interest they must cost the same. Sell the call, buy the put, buy the stock: 3 of profit whatever happens. See [Options](#options).
:::

:::qa 8. Three variables all have the same pairwise correlation ρ. What is the lowest possible ρ?
$-1/2$. See [Linear algebra](#linear-algebra).
:::

:::qa 9. $W_t$ is a Brownian motion. What is the correlation between $W_1$ and $W_4$?
$\min(1, 4)/\sqrt{1 \times 4} = 0.5$. See [Stochastic calculus](#stochastic).
:::

:::qa 10. A backtest shows a Sharpe ratio of 1 over four years. How sure are you that the true value is above zero?
The standard error is about $1/\sqrt{4} = 0.5$, so it is 2 standard errors from zero. That is only fair evidence, and none at all if it was the best of 50 tries. See [Signals](#alpha-research).
:::

**0 to 3 right:** do the eight weeks below, after the probability pages. **4 to 7:** do the eight weeks. **8 or more:** go to [Hard problems](#quant-hard) and the [mock interviews](#quant-mock).

## Eight weeks, about 90 minutes a day

Fifteen minutes of every day go to [Mental maths](#mental-math). It improves with daily practice and not with long sessions.

| Week | Study | Do | Move on when you can |
|---|---|---|---|
| 1 | [Counting](#counting), [Conditional](#conditional), [Random variables](#random-variables) | Solve each worked example from a blank page | Find an expectation with indicators in 2 minutes |
| 2 | [Joint](#joint), [Limit theorems](#limit-theorems), [Processes](#processes) | Ten questions from the [drill](#drill), level 2 and 3 | Solve gambler's ruin and a Markov chain aloud |
| 3 | [Puzzles](#puzzles), [Betting](#quant-games) | Explain one puzzle a day to somebody | Give a rough answer before the exact one |
| 4 | [Market making](#market-game), [Game theory](#game-theory) | Play the game 20 times. Then play with a friend | Finish with a profit in most games, and say why you moved |
| 5 | [Regression](#regression), [Linear algebra](#linear-algebra) | Derive least squares in three ways | Answer "what if you double the data?" at once |
| 6 | [Time series](#time-series), [Signals](#alpha-research) | Backtest one simple idea, and write down everything that could be wrong with it | Give five reasons why a good backtest can be false |
| 7 | [Options](#options), [Stochastic calculus](#stochastic), [Coding](#quant-coding) | Two coding problems a day, with a clock | Price an option on a die in your head |
| 8 | [Hard problems](#quant-hard), [Mocks](#quant-mock) | One full mock a day, aloud, recorded | Recover from a wrong turn without going silent |

**Trader:** spend more time on weeks 3 and 4, and touch week 6 only lightly. **Researcher:** weeks 5 and 6 matter most. Do not skip week 3, because probability puzzles come first almost everywhere.

## What reading cannot give you

- **Speed.** Only a clock and daily practice help.
- **Playing against a person.** The game on this site does not try to confuse you. A trader does. Practise with a friend who asks "are you sure?" after correct answers too.
- **Your own story.** Researchers are asked about past work in great detail. Prepare one project so well that you can defend every choice.
- **A guarantee.** These firms reject most strong candidates, often because of one round on one day. Apply to many, and apply again a year later.

:::keys Key takeaways
- Know the role: trader, researcher or developer.
- Think aloud: assumption, rough answer, exact answer, check.
- Fifteen minutes of arithmetic a day, from day one.
- Changing your mind well is a skill that is scored.
:::

## References

1. Jane Street. [Trading interviews](https://janestreet.com/trading-interviews). The firm's own description of its rounds and of what it looks for, with a recorded mock interview. Read December 2026.
2. Aced. [Quant researcher interview guide](https://www.aced.io/blog/quant-researcher-interview-guide). Built from candidate reports for ten firms. It says that interviewers judge how you check a result about as closely as the model itself.
3. QuantVault. [Optiver online assessment](https://quantvault.org/optiver-online-assessment.html). Candidate-reported sections, times and scoring.
4. techinterview.org. [Optiver trading game rounds](https://www.techinterview.org/post/3233476019/optiver-trading-game-rounds/). How the market-making game runs and what is judged.
5. OphyAI. [Susquehanna interview guide](https://ophyai.com/blog/company-guides/susquehanna-interview-guide). Quotes the firm on using poker to teach decisions under uncertainty.
6. Glassdoor. [HRT quant researcher review](https://www.glassdoor.com/Interview/Hudson-River-Trading-Interview-E470937-RVW99471833.htm). One candidate's account of the rounds.
7. TraderMath. [Jump Trading interview guide](https://www.tradermath.org/articles/jump-trading-interview-guide). June 2026.
8. QuantVault. [Graviton interview process](https://quantvault.org/graviton-research-capital-interview-process.html). Candidate-reported stages.
9. QuantInsti. [HFT and proprietary trading firms](https://www.quantinsti.com/articles/hft-prop-trading-firms/). Lists offices in India.
10. IMC. [Quantitative researcher, Mumbai](https://job-boards.eu.greenhouse.io/imc/jobs/4983672101). Job advertisement seen in December 2026.
