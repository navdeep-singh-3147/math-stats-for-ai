import heapq
class Book:
    def __init__(s): s.bids, s.asks, s.t = [], [], 0
    def order(s, side, price, size):
        mine, other, sign = (s.bids, s.asks, 1) if side == "buy" else (s.asks, s.bids, -1); fills = []; s.t += 1
        while size and other and sign * price >= sign * abs(other[0][0]):       # prices cross: trade
            p, t, q = other[0]; n = min(q, size); fills.append((abs(p), n)); size -= n
            if n == q: heapq.heappop(other)
            else: other[0] = (p, t, q - n)                                       # same place in the queue
        if size: heapq.heappush(mine, (-price if side == "buy" else price, s.t, size))
        return fills
b = Book()
for o in [("sell", 101, 5), ("sell", 100, 3), ("sell", 100, 4), ("buy", 98, 6)]: b.order(*o)
print("buy 9 at up to 101 ->", b.order("buy", 101, 9))
print("sell 8 at 97 or more ->", b.order("sell", 97, 8))
print("best bid", b.bids[0] if b.bids else None, "  best ask", b.asks[0])
