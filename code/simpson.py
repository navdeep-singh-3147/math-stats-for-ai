data = {                    #  (buyers, visitors)
    "new users":       {"old page": (100, 2000), "new page": (480, 8000)},
    "returning users": {"old page": (1600, 8000), "new page": (420, 2000)},
}
tot = {"old page": [0, 0], "new page": [0, 0]}
for group, arms in data.items():
    for arm, (b, v) in arms.items():
        tot[arm][0] += b; tot[arm][1] += v
        print(f"{group:16} {arm}: {b / v:6.1%}")
for arm, (b, v) in tot.items():
    print(f"{'everyone':16} {arm}: {b / v:6.1%}")

# compare like with like: weight each group by its share of all visitors
share = {g: sum(v for _, v in arms.values()) / 20000 for g, arms in data.items()}
for arm in tot:
    print(f"{'adjusted':16} {arm}: {sum(share[g] * data[g][arm][0] / data[g][arm][1] for g in data):6.1%}")
