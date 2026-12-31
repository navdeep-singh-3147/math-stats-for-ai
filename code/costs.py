import numpy as np
print("A signal earns this many basis points per unit held, and fades over time. Each trade costs 10 bp.")
print("half-life   gross a day   replaced a day   cost a day   net a day")
for hl, gross in ((0.5, 6.0), (2, 3.0), (10, 1.5), (40, 0.6)):
    turnover = 1 - 0.5 ** (1 / hl); cost = 10 * turnover
    print(f"{hl:6} days {gross:10.1f} {turnover:15.0%} {cost:12.2f} {gross - cost:11.2f}")
