import numpy as np
rng = np.random.default_rng(107); R = 400_000
inc = rng.normal(size=(R, 5)); k = np.arange(1, 6); base = inc.cumsum(1) / np.sqrt(k)
B = {"1.96 at every look": np.full(5, 1.96), "Pocock": np.full(5, 2.413), "O'Brien-Fleming": 2.040 * np.sqrt(5 / k)}
drift = 2.8 * np.sqrt(k / 5)                                     # effect a fixed test finds with 80% power
print(f"{'rule':22}{'false alarms':>13}{'power':>8}{'data used if effect is real':>30}")
for name, b in B.items():
    z = base + drift; hit = z > b; first = np.where(hit.any(1), hit.argmax(1), 4)
    print(f"{name:22}{np.mean((abs(base) > b).any(1)):13.1%}{hit.any(1).mean():8.0%}{np.mean(first + 1) / 5:30.0%}")
