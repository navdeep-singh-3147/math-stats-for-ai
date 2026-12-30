import math

def collision(k, n):
    """Exact chance that k random items from n values contain a repeat."""
    log_all_different = sum(math.log1p(-i / n) for i in range(k))
    return 1 - math.exp(log_all_different)

approx = lambda k, n: 1 - math.exp(-k * (k - 1) / (2 * n))

print("23 people, 365 days      ", round(collision(23, 365), 4), " approx", round(approx(23, 365), 4))
print("100,000 IDs, 32 bits     ", round(collision(100_000, 2**32), 4), " approx", round(approx(100_000, 2**32), 4))
print("100,000 IDs, 64 bits     ", f"{approx(100_000, 2**64):.1e}")
print("IDs for a 50% chance, 32 bits:", round(1.1774 * math.sqrt(2**32)))
