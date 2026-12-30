import numpy as np
rng = np.random.default_rng(181); T = 20_000
rate = {("student", "A"): .10, ("student", "B"): .04, ("professional", "A"): .04, ("professional", "B"): .09}
def run(context):
    c = {}; clicks = 0
    for _ in range(T):
        who = "student" if rng.random() < .5 else "professional"
        key = lambda x: (who if context else "all", x)
        x = max("AB", key=lambda x: rng.beta(*c.get(key(x), (1, 1))))
        y = rng.random() < rate[who, x]; clicks += y
        a, b = c.get(key(x), (1, 1)); c[key(x)] = (a + y, b + 1 - y)
    return clicks / T
print(f"one best headline for everybody: {np.mean([run(False) for _ in range(20)]):.2%}")
print(f"best headline for each kind    : {np.mean([run(True) for _ in range(20)]):.2%}   (ideal 9.50%)")
