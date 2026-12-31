def best_one(p):                                 # keep the lowest price so far
    low, best = p[0], 0
    for x in p: low = min(low, x); best = max(best, x - low)
    return best
def best_k(p, k, fee=0):                         # at most k trades, with a fee for each
    cash, hold = [0] * (k + 1), [float("-inf")] * (k + 1)
    for x in p:
        for j in range(1, k + 1):
            hold[j] = max(hold[j], cash[j - 1] - x)
            cash[j] = max(cash[j], hold[j] + x - fee)
    return cash[k]
p = [7, 1, 5, 3, 6, 4, 9, 2, 8]
print("one trade:", best_one(p), "  two trades:", best_k(p, 2), "  many trades with a fee of 2:", best_k(p, 5, 2))
