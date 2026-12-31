from functools import lru_cache
from fractions import Fraction as F

@lru_cache(None)
def final_total(s):                    # average final total, if the total is s now
    return F(s) if s >= 20 else sum(final_total(s + k) for k in range(1, 7)) / 6
print("exact average final total:", round(float(final_total(0)), 4))

@lru_cache(None)
def cards(r, b):                       # r red (+1) and b black (-1) are left. Stop at any time. Best average gain from here
    if r == 0: return F(0)
    if b == 0: return F(r)
    return max(F(0), F(r, r + b) * (1 + cards(r - 1, b)) + F(b, r + b) * (-1 + cards(r, b - 1)))
print("red and black card game, 26 of each:", round(float(cards(26, 26)), 4))

@lru_cache(None)
def pig(s):                            # each roll adds to s, but a 1 loses everything. Stop at any time
    return F(s) if s >= 40 else max(F(s), sum(pig(s + k) for k in range(2, 7)) / 6)
print("press-your-luck die: stop at", min(s for s in range(40) if pig(s) == s and s > 0), " value", round(float(pig(0)), 3))
