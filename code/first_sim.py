import random
random.seed(5)

def play_once():
    """Two dice: is the sum 9 or more?"""
    return random.randint(1, 6) + random.randint(1, 6) >= 9

for n in (10, 100, 10_000, 1_000_000):
    share = sum(play_once() for _ in range(n)) / n
    print(f"{n:>9,} games: {share:.4f}")
print("exact answer: 10/36 =", round(10 / 36, 4))
