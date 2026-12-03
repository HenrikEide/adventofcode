y = "roygbv"
curr = "r"
dist = 0

for x in input():
    c = y.index(curr)
    n = y.index(x)
    if x == curr:
        dist += 6
    elif n < c:
        dist += n - (c - 6)
    else:
        dist += n - c
    curr = x

print(dist)
