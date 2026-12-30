import numpy as np
from functools import lru_cache
rng = np.random.default_rng(11)

print("1  cards before first ace   ", round(np.mean([np.argmax(rng.permutation(52) < 4) for _ in range(40000)]), 2))
print("4  noodle loops             ", round(sum(1 / (2 * k - 1) for k in range(1, 101)), 2))

pts = rng.random((200_000, 4)); pts.sort(axis=1)                 # points on a circle of length 1
gaps = np.diff(np.c_[pts, pts[:, 0] + 1], axis=1)
print("5  4 points in a half circle", round(np.mean(gaps.max(axis=1) >= 0.5), 3))

wins = 0
for _ in range(40000):
    s = ""
    while s[-3:] not in ("HHT", "HTT"): s += "HT"[rng.integers(2)]
    wins += s[-3:] == "HHT"
print("7  HHT before HTT           ", round(wins / 40000, 3))

kept = []
while len(kept) < 40000:
    n = 0
    while True:
        r = rng.integers(1, 7); n += 1
        if r % 2: break
        if r == 6: kept.append(n); break
print("10 rolls to a 6, all even   ", round(np.mean(kept), 2))
print("14 prisoners                ", round(1 - sum(1 / k for k in range(51, 101)), 3))

@lru_cache(None)
def V(r, b):
    if r == 0: return b          # only black left: stop now
    if b == 0: return 0                               # only red left: take them all, score ends at 0
    return max(b - r, r / (r + b) * V(r - 1, b) + b / (r + b) * V(r, b - 1))
print("16 red/black card game      ", round(V(26, 26), 3))

def duel():
    # A deliberately misses, B shoots C, then the two left alternate
    if rng.random() < .5:                             # B hits C, A shoots first against B
        while True:
            if rng.random() < 1/3: return 1
            if rng.random() < 1/2: return 0
    return rng.random() < 1/3                         # C kills B, A gets one shot at C
print("19 A survives by missing    ", round(np.mean([duel() for _ in range(100000)]), 3))
