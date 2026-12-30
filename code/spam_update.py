from math import log, exp

prior = 0.20                                   # share of mail that is spam
#            P(word|spam)  P(word|ham)
words = {"invoice":  (0.10, 0.08),
         "winner":   (0.12, 0.004),
         "meeting":  (0.02, 0.15)}

def posterior(seen, prior):
    log_odds = log(prior / (1 - prior))
    for w in seen:
        s, h = words[w]
        log_odds += log(s / h)
        p = 1 / (1 + exp(-log_odds))
        print(f"   after {w!r:10} ratio {s/h:5.2f}   P(spam) = {p:.3f}")
    return p

print("mail 1"); posterior(["invoice", "winner"], prior)
print("mail 2"); posterior(["winner", "meeting"], prior)
