import numpy as np, statsmodels.api as sm
rng = np.random.default_rng(31)
n = 200_000
ols = lambda y, *x: sm.OLS(y, sm.add_constant(np.column_stack(x))).fit().params[1]

engaged = rng.normal(size=n)                                   # confounder
chat    = (0.8 * engaged + rng.normal(size=n) > 0).astype(float)
solved  = 0.6 * chat + rng.normal(size=n)                      # mediator
renew   = 0.5 * solved + 0.2 * chat + 0.7 * engaged + rng.normal(size=n)
survey  = chat + renew + rng.normal(size=n)                    # collider

print("true total effect: 0.2 + 0.6 x 0.5    = 0.50")
print(f"no controls                           = {ols(renew, chat):.2f}")
print(f"control confounder (right)            = {ols(renew, chat, engaged):.2f}")
print(f"  ... and the mediator                = {ols(renew, chat, engaged, solved):.2f}")
print(f"  ... and the collider                = {ols(renew, chat, engaged, survey):.2f}")
