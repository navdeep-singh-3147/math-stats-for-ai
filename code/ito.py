import numpy as np
rng = np.random.default_rng(223); n, steps = 20_000, 500; dt = 1 / steps
dW = rng.normal(0, dt**.5, (n, steps)); W = np.cumsum(dW, 1); before = np.c_[np.zeros(n), W[:, :-1]]
I = (before * dW).sum(1)                                  # the bet is placed BEFORE the step is known
print("sum of W dW against (W^2 - t)/2, largest gap of 3 paths:", np.abs(I - (W[:, -1]**2 - 1) / 2)[:3].max().round(3))
print("average", I.mean().round(3), "  variance", I.var().round(3), " (theory: 0 and 1/2)")
print("same sum, but looking ahead by one step: average", (W * dW).sum(1).mean().round(3))
S = np.exp((0.0 - 0.4**2 / 2) + 0.4 * W[:, -1])
print("stock without drift, volatility 40%: average", S.mean().round(3), "  median", np.median(S).round(3))
