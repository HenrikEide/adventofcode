from sys import stdin
from itertools import combinations

grid = stdin.readlines()
xs = []
for line in grid:
    x = []
    for i, n in enumerate(line):
        if n == "#":
            x.append(i)
    xs.append(list(combinations(x, 2)))

print(xs)

tot = 0
for i, x in enumerate(xs):
    for p in x:
        dx = i + p[1] - p[0]
        if dx >= len(xs):
            continue
        tot += p in xs[dx]

print(tot)

