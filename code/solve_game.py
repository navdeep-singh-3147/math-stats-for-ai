import numpy as np
from scipy.optimize import linprog
def solve(A):
    """A[i][j] = what the row player wins. Returns the row player's mix and the value of the game."""
    A = np.array(A, float); m, n = A.shape
    # maximise v so that the mix earns at least v against every column
    r = linprog(np.r_[np.zeros(m), -1], A_ub=np.c_[-A.T, np.ones(n)], b_ub=np.zeros(n),
                A_eq=[np.r_[np.ones(m), 0]], b_eq=[1], bounds=[(0, 1)] * m + [(None, None)])
    return r.x[:m].round(3), round(r.x[-1], 3)

print("uneven coins           ", *solve([[3, -2], [-2, 1]]))
print("rock paper scissors    ", *solve([[0, -1, 1], [1, 0, -1], [-1, 1, 0]]))
print("match 1, 2, 3 or pay 1 ", *solve([[1, -1, -1], [-1, 2, -1], [-1, -1, 3]]))
