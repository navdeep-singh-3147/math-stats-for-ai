import numpy as np
from scipy import stats
rng = np.random.default_rng(53)

b, c = 12, 6                                              # fixed by the new version, broken by it
print("exact McNemar p =", round(stats.binomtest(b, b + c).pvalue, 3))

# Paired and unpaired error bars for the same difference
n, d = 200, (b - c) / 200
paired = np.sqrt((b + c) / n - d**2) / np.sqrt(n)
unpaired = np.sqrt(.78 * .22 / n + .81 * .19 / n)
print(f"difference {d:+.1%}   paired +/- {1.96*paired:.1%}   unpaired +/- {1.96*unpaired:.1%}")

# More questions or more repeats? Budget: 1,000 runs.
q_sd, run_noise = 1.6, None
def se(questions, repeats, reps=3000):
    m = []
    for _ in range(reps):
        p = 1 / (1 + np.exp(-(1.2 + q_sd * rng.normal(size=questions))))      # some questions are hard
        m.append(rng.binomial(repeats, p).mean() / repeats)
    return np.std(m)
for q, r in [(1000, 1), (500, 2), (200, 5), (50, 20)]:
    print(f"{q:5} questions x {r:2} repeats: standard error {se(q, r):.2%}")

need = lambda delta, disagree: int(np.ceil((1.96 * np.sqrt(disagree) + 0.84 * np.sqrt(disagree - delta**2))**2 / delta**2))
print("questions for 80% power, 3-point gain, 9% of answers change :", need(.03, .09))
print("questions for 80% power, 3-point gain, 25% of answers change:", need(.03, .25))
