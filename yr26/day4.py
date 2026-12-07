from sys import stdin

xs: list[str] = [x.strip() for x in stdin.readlines()]
xs2 = "".join(xs)


def check(sx: set):
    lsx = len(sx)
    return lsx == 1 or (lsx == 2 and "?" in sx)


tot = 0
for x in [xs2]:
    for i, _ in enumerate(x, start=1):
        if all(check(set(x[l::i])) for l in range(i)):
            tot += i
            break

print(tot)
