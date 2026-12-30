import numpy as np
rng = np.random.default_rng(5)

def coverage(draw, truth, n, reps=4000):
    hits = 0
    for _ in range(reps):
        x = draw(n)
        half = 1.96 * x.std(ddof=1) / np.sqrt(n)
        hits += abs(x.mean() - truth) <= half
    return hits / reps

cases = {
    "exponential (skew 2)":        (lambda n: rng.exponential(1, n), 1.0),
    "lognormal, sigma 1 (skew 6)": (lambda n: rng.lognormal(0, 1, n), np.exp(0.5)),
    "revenue: 2% buy, lognormal":  (lambda n: (rng.random(n) < .02) * rng.lognormal(7, 1, n), .02 * np.exp(7.5)),
}
print(f"{'real coverage of a 95% interval':32}" + "".join(f"{'n=' + str(n):>9}" for n in (30, 200, 2000, 10000)))
for name, (draw, truth) in cases.items():
    print(f"{name:32}" + "".join(f"{coverage(draw, truth, n):9.3f}" for n in (30, 200, 2000, 10000)))
