import random
from collections import Counter
random.seed(5)
def shuffle(a):                                  # Fisher-Yates: every order is equally likely
    for i in range(len(a) - 1, 0, -1):
        j = random.randint(0, i); a[i], a[j] = a[j], a[i]
    return a
def bad(a):                                      # swaps with ANY position: looks fine, but is not
    for i in range(len(a)):
        j = random.randint(0, len(a) - 1); a[i], a[j] = a[j], a[i]
    return a
for f in (shuffle, bad):
    c = Counter("".join(f(list("abc"))) for _ in range(60_000)); print(f.__name__.ljust(8), dict(sorted(c.items())))
def die7():                                      # a fair 1 to 7 from a fair 1 to 5
    while True:
        x = 5 * (random.randint(1, 5) - 1) + random.randint(1, 5)
        if x <= 21: return (x - 1) % 7 + 1
c = Counter(die7() for _ in range(70_000)); print("die7    ", [c[k] for k in range(1, 8)])
