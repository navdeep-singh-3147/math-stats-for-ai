import numpy as np
P = np.array([[0.85, 0.10, 0.05],        # active
              [0.25, 0.60, 0.15],        # dormant
              [0.00, 0.00, 1.00]])       # cancelled

start = np.array([1.0, 0, 0])
for k in (1, 6, 12):
    print(f"after {k:2} months:", np.round(start @ np.linalg.matrix_power(P, k), 3))

Q = P[:2, :2]
life = np.linalg.inv(np.eye(2) - Q) @ np.ones(2)
print("expected months until cancel: from active %.1f, from dormant %.1f" % tuple(life))

# If a win-back campaign lifts dormant -> active from 25% to 35%
Q2 = np.array([[0.85, 0.10], [0.35, 0.50]])
print("with win-back, from active: %.1f months" % (np.linalg.inv(np.eye(2) - Q2) @ np.ones(2))[0])
