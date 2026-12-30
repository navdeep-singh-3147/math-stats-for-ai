import numpy as np
from math import factorial, exp
def erlang_c(a, s):
    """Chance that a caller has to wait: offered load a, s agents."""
    top = a**s / factorial(s) * s / (s - a)
    return top / (sum(a**k / factorial(k) for k in range(s)) + top)
rate, handle = 120, 6 / 60                       # calls per hour, hours per call
a = rate * handle
for s in range(13, 18):
    pw = erlang_c(a, s); mu = 1 / handle
    within = 1 - pw * exp(-(s - a) * mu * 20 / 3600)
    print(f"{s} agents: busy {a/s:.0%}, chance to wait {pw:.0%}, answered within 20 s {within:.0%}, mean wait {3600*pw/((s-a)*mu):.0f} s")
