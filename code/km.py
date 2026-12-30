import numpy as np
T    = np.array([3, 5, 8, 10, 12])
left = np.array([1, 1, 0, 1, 0])          # 1 = churned, 0 = still a customer (censored)

S = 1.0
print("month  at risk  left  survival")
for t in np.unique(T[left == 1]):
    n, d = np.sum(T >= t), np.sum((T == t) & (left == 1))
    S *= 1 - d / n
    print(f"{t:5} {n:8} {d:5} {S:9.2f}")
