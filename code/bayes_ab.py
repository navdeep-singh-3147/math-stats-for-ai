import numpy as np
rng = np.random.default_rng(6)
D = 400_000

def compare(kA, nA, kB, nB, a=6, b=114):
    A = rng.beta(a + kA, b + nA - kA, D)
    B = rng.beta(a + kB, b + nB - kB, D)
    lift = B - A
    return (np.mean(B > A), np.percentile(lift, [2.5, 97.5]),
            np.mean(np.maximum(A - B, 0)))              # expected loss if we ship B

for label, args in {"early, 1,000 per arm": (50, 1000, 62, 1000),
                    "later, 10,000 per arm": (500, 10_000, 570, 10_000)}.items():
    pr, (lo, hi), loss = compare(*args)
    print(f"{label:22} P(B > A) = {pr:.3f}   lift {lo*100:+.2f} to {hi*100:+.2f} points   expected loss {loss*100:.3f} points")

# Thompson sampling: three ads, traffic follows the evidence
true = np.array([0.05, 0.045, 0.07]); win = np.full(3, 6.0); lose = np.full(3, 114.0); shown = np.zeros(3, int)
for _ in range(20_000):
    i = np.argmax(rng.beta(win, lose)); y = rng.random() < true[i]
    win[i] += y; lose[i] += 1 - y; shown[i] += 1
print("Thompson sampling, views per ad:", shown, " clicks lost vs always best:", round(float((shown * (0.07 - true)).sum())))
print("Equal split would have lost    :", round(20_000 * float((0.07 - true).mean())))
