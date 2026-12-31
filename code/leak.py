import numpy as np
rng = np.random.default_rng(229); T, N = 252 * 5, 300
r = rng.normal(0, 0.02, (T, N))                                             # pure noise: nothing can work
sharpe = lambda x: x.mean() / x.std() * 252**.5
def test(signal, ret): z = signal - signal.mean(1, keepdims=True); return sharpe((z * ret).mean(1))
avg3 = (r[2:] + r[1:-1] + r[:-2]) / 3                                       # three-day average that ends today
print(f"trade tomorrow's return with today's average : Sharpe {test(avg3[:-1], r[3:]):6.1f}")
print(f"off by one row: trade TODAY's return with it : Sharpe {test(avg3, r[2:]):6.1f}")

tries = [test(rng.normal(size=(T, N)), r) for _ in range(300)]
print(f"best of 300 random signals over 5 years      : Sharpe {max(tries):6.1f}")

alive = r.sum(0) > np.quantile(r.sum(0), 0.2)                               # drop the worst 20% of companies
print(f"buy everything that 'still exists today'     : Sharpe {sharpe(r[:, alive].mean(1)):6.1f}")
