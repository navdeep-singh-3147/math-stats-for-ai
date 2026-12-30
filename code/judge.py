import numpy as np
rng = np.random.default_rng(59)

true_rate = 0.70; TPR, FPR = 0.95, 0.20
def judge(truth): return np.where(truth, rng.random(len(truth)) < TPR, rng.random(len(truth)) < FPR)

raw, corrected, small = [], [], []
for _ in range(2000):
    big = rng.random(5000) < true_rate                      # judge scores all of these
    lab = rng.random(400) < true_rate                       # humans label these too
    jb, jl = judge(big), judge(lab)
    tpr, fpr = jl[lab].mean(), jl[~lab].mean()              # judge's error rates, estimated
    raw.append(jb.mean()); corrected.append((jb.mean() - fpr) / (tpr - fpr)); small.append(lab.mean())
for name, v in {"judge pass rate, uncorrected": raw, "corrected with 400 labels": corrected, "400 human labels only": small}.items():
    print(f"{name:30} average {np.mean(v):.3f}   spread {np.std(v):.3f}   (truth {true_rate})")
