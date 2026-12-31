from collections import deque
def window_max(a, k):
    q, out = deque(), []                         # positions, with values from high to low
    for i, x in enumerate(a):
        while q and a[q[-1]] <= x: q.pop()       # a smaller, older value can never win again
        q.append(i)
        if q[0] <= i - k: q.popleft()            # too old
        if i >= k - 1: out.append(a[q[0]])
    return out
print(window_max([5, 3, 4, 8, 1, 2, 7, 6], 3))
