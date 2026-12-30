import numpy as np
from scipy import stats
from statsmodels.stats.contingency_tables import mcnemar
rng = np.random.default_rng(12)
p = lambda x: "p < 0.0001" if x < 1e-4 else f"p = {x:.4f}"

# 1. Paired data: the same 40 stores before and after a layout change
base = rng.normal(100, 25, 40); before = base + rng.normal(0, 4, 40); after = base + 3 + rng.normal(0, 4, 40)
print("Layout change, unpaired Welch t :", p(stats.ttest_ind(after, before, equal_var=False).pvalue))
print("Layout change, paired t         :", p(stats.ttest_rel(after, before).pvalue))

# 2. Chi-square: does plan choice depend on channel?
table = np.array([[120, 60, 20], [90, 80, 30]])               # rows: ads, referral. columns: free, pro, team
chi2, pv, dof, exp = stats.chi2_contingency(table)
print(f"Plan by channel, chi-square     : chi2 = {chi2:.2f}, dof = {dof}, {p(pv)}")
print("   expected under independence  :", np.round(exp[0], 1))

# 3. Fisher: a rare side effect, 1/50 vs 7/50
print("Rare event, Fisher's exact      :", p(stats.fisher_exact([[1, 49], [7, 43]])[1]))

# 4. McNemar: two models on the same 500 questions
#            B right  B wrong
both = [[340,     25],      # A right
        [ 48,     87]]      # A wrong
print("Model A 73.0% vs B 77.6%, McNemar:", p(mcnemar(both, exact=True).pvalue))
print("   same totals, wrongly unpaired :", p(stats.chi2_contingency([[365, 135], [388, 112]], correction=False)[1]))

# 5. ANOVA: three variants
g = [rng.normal(m, 10, 80) for m in (50, 50, 55)]
print("Three variants, ANOVA           :", p(stats.f_oneway(*g).pvalue))
print("   which pairs differ (Tukey)    :", [f"{i}-{j}" for i in range(3) for j in range(i) if stats.tukey_hsd(*g).pvalue[i, j] < .05])

# 6. Permutation test for the 90th percentile of latency
a, b = rng.lognormal(5, .6, 400), rng.lognormal(5, .75, 400)
obs = np.percentile(b, 90) - np.percentile(a, 90); allv = np.r_[a, b]
null = []
for _ in range(4000):
    s = rng.permutation(allv); null.append(np.percentile(s[400:], 90) - np.percentile(s[:400], 90))
print(f"p90 latency, permutation        : B - A = {obs:.0f} ms, {p((1 + np.sum(np.abs(null) >= abs(obs))) / 4001)}")
