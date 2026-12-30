x = [2, 4, 9]
n = len(x)
x_bar = sum(x) / n                      # x with a bar: the average

total = 0
for x_i in x:                           # the big sigma, with i = 1 to n
    total += (x_i - x_bar) ** 2         # what stands to the right of the sigma
s2 = total / (n - 1)                    # the fraction in front
print("average", x_bar, "  variance", s2)
