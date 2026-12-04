from sys import stdin
from itertools import combinations

grid = stdin.readlines()
xs = []
for i, x in enumerate(grid):
    for j, y in enumerate(x):
        if y == "#":
            xs.append((i, j))
pairs = list(combinations(xs, 2))
xset = set(xs)

tot = 0
for a, b in pairs:
    dx = b[0] - a[0]
    dy = b[1] - a[1]
    tot += (a[0] - dy, a[1] + dx) in xset and (b[0] - dy, b[1] + dx) in xset
    tot += (a[0] + dy, a[1] - dx) in xset and (b[0] + dy, b[1] - dx) in xset
print(tot)
