import numpy as np, random
from collections import Counter
random.seed(3); rng = np.random.default_rng(3)

def rand5(): return random.randint(1, 5)

def rand7():
    while True:
        cell = 5 * (rand5() - 1) + rand5()          # uniform on 1..25
        if cell <= 21: return (cell - 1) % 7 + 1    # keep 21 = 3 x 7 cells, retry on 22..25

def reservoir(stream, k):
    kept = []
    for i, item in enumerate(stream, 1):
        if i <= k: kept.append(item)
        elif random.random() < k / i: kept[random.randrange(k)] = item
    return kept

def shuffle(a):
    for i in range(len(a) - 1):
        j = random.randrange(i, len(a)); a[i], a[j] = a[j], a[i]
    return a

def in_circle():
    """Uniform point in a unit disc: the radius needs a square root."""
    r, t = np.sqrt(rng.random()), 2 * np.pi * rng.random()
    return r * np.cos(t), r * np.sin(t)

N = 70_000
c = Counter(rand7() for _ in range(N)); print("rand7 shares      ", [round(c[i] / N, 3) for i in range(1, 8)])
c = Counter(x for _ in range(N // 2) for x in reservoir(range(10), 3)); print("reservoir, 3 of 10", [round(c[i] / (N // 2), 3) for i in range(10)])
c = Counter(tuple(shuffle([1, 2, 3])) for _ in range(N)); print("shuffle, 6 orders ", sorted(round(v / N, 3) for v in c.values()))
r = np.array([np.hypot(*in_circle()) for _ in range(20000)]); print("disc: share within half the radius", round(np.mean(r < .5), 3), "(area says 0.25)")
e = -np.log(rng.random(100_000)) / 2; print("exponential, rate 2: mean", round(e.mean(), 3), " P(X > 1)", round(np.mean(e > 1), 3), "vs", round(np.exp(-2), 3))
