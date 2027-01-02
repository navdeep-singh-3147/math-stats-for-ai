# Math and Statistics for AI

Probability and statistics from first principles to senior interview level, with worked examples, Python you can run, clickable diagrams and simulators. More math for ML, deep learning and GenAI is planned.

**Read it online:** https://navdeep-singh-3147.github.io/math-stats-for-ai/

## What's inside

| Section | Topics |
|---|---|
| Get started | How to read the notation, the maths you need first, how to structure an answer out loud |
| Probability | Counting, Bayes, expectation, distributions, limit theorems, random processes, puzzles |
| Statistics | Sampling, estimation, intervals, testing, ANOVA, Bayesian inference, several variables at once, regression, count models, time series |
| Applied | A/B testing, bandits, causal inference, statistics for ML and LLM systems, simulation |
| Trading firms | Mental maths trainer, betting and market-making games, game theory, options, linear algebra, stochastic calculus, signals and backtests, coding, 40 hard problems, mocks |
| Interviews | Scenarios, mock interviews, a 322-question bank, a timed drill |
| Practice | Study plans, formula sheet, glossary |

## Where to start

- **New to the subject:** read Probability first, then Statistics. The Introduction explains why.
- **Interview soon:** open the Study plan and follow the 12-day track.
- **Just practising:** use Drill mode.

Skip the "Going deeper" sections on a first read.

## Run it locally

The pages load from separate files, so opening `index.html` directly will not work. Start a small server in the repo folder:

```bash
python -m http.server 8000
```

Then open http://localhost:8000. Formulas and fonts load from public CDNs, so you need an internet connection.

## Run the examples

Every program shown on the pages is in `code/`. You need Python 3 and:

```bash
pip install numpy scipy statsmodels scikit-learn
python3 code/birthday.py
```

## Repo layout

```text
index.html    site shell: navigation, styles, simulators
src/          page sources in Markdown
code/         the Python programs shown on the pages
pages/        built pages served by the site, plus question and search data
build.py      builds src/ into pages/ and inserts each program's real output
speak.py      turns a formula into plain words
notation.py   what each symbol means on each page, and notes for the main formulas
searchindex.py  builds pages/search.json, the index behind the search box
aliases.py    other names people search for, such as Gaussian for normal
flow.py       draws the flow diagrams, sizing each box to its text
```

To change a page, edit its file in `src/`, then rebuild:

```bash
pip install markdown pillow
python3 build.py
```

## Planned

- [ ] Linear algebra
- [ ] Calculus
- [ ] Optimization
- [ ] Information theory
- [ ] Math inside the models: attention, normalisation, diffusion

## Corrections

Found a mistake? Open an issue with the page name and the line that looks wrong.

## Credits

Written with the help of Claude. Sources are listed at the end of each page.
