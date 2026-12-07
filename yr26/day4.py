from sys import stdin

xs = [x.strip() for x in stdin.readlines()]


def check(sx: set):
    lsx = len(sx)
    return lsx == 1 or (lsx == 2 and "?" in sx)


tot = 0
for x in xs:
    for i, _ in enumerate(x, start=1):
        sx = set(x[::i])
        if all(check(set(x[l::i])) for l in range(i)):
            tot += i
            break

print(tot)
