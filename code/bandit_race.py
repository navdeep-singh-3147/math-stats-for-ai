import numpy as np
rng = np.random.default_rng(179)
true = np.array([0.05, 0.05, 0.06, 0.08]); K, T, runs = 4, 10_000, 200

def play(rule):
    n = np.zeros((runs, K)); w = np.zeros((runs, K)); R = np.arange(runs)
    for t in range(T):
        if t < K: a = np.full(runs, t)
        elif rule == "equal split": a = np.full(runs, t % K)
        elif rule == "greedy": a = (w / n).argmax(1)
        elif rule == "epsilon 10%": a = np.where(rng.random(runs) < .1, rng.integers(0, K, runs), (w / n).argmax(1))
        elif rule == "UCB": a = (w / n + np.sqrt(2 * np.log(t + 1) / n)).argmax(1)
        elif rule == "UCB, small bonus": a = (w / n + np.sqrt(2 * .08 * .92 * np.log(t + 1) / n)).argmax(1)
        else: a = rng.beta(w + 1, n - w + 1).argmax(1)
        n[R, a] += 1; w[R, a] += rng.random(runs) < true[a]
    return (n * (true.max() - true)).sum(1), n[:, 3] / T

print(f"{'rule':20}{'clicks lost':>12}{'worst 10% of runs':>20}{'traffic to the best':>22}")
for r in ("equal split", "greedy", "epsilon 10%", "UCB", "UCB, small bonus", "Thompson"):
    lost, share = play(r); print(f"{r:20}{lost.mean():12.0f}{np.quantile(lost, .9):20.0f}{share.mean():22.0%}")
