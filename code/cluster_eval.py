import numpy as np
rng = np.random.default_rng(131)
def data(docs=40, per=10):
    ease = rng.normal(0.9, 1.3, docs)                                  # some documents are hard
    return rng.random((docs, per)) < 1 / (1 + np.exp(-ease))[:, None]
truth = np.mean(1 / (1 + np.exp(-rng.normal(0.9, 1.3, 2_000_000))))
hit = np.zeros(2); width = np.zeros(2); R = 4000
for _ in range(R):
    x = data().astype(float); m = x.mean(); N = x.size
    naive = np.sqrt(m * (1 - m) / N)
    g = (x - m).sum(1); clustered = np.sqrt((g ** 2).sum() * len(g) / (len(g) - 1)) / N       # sum residuals inside a document first
    for i, s in enumerate((naive, clustered)): hit[i] += abs(m - truth) < 1.96 * s; width[i] += 1.96 * s
print("400 questions from 40 documents")
for n, h, w in zip(("treat as 400 independent", "cluster by document"), hit / R, width / R): print(f"{n:26} +/- {w:.1%}   really covers the truth {h:.0%}")
