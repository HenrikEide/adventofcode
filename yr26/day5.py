from sys import stdin

xs = [x[1:-1] for x in stdin.read().split()]


def press(d: str, button: str):
    match button:
        case "oct":
            return oct(int(d))[2:]
        case "bksp":
            return d[:-1] or "0"
        case _ if "->" in button:
            a, b = button.split("->")
            return d.replace(a, b)
        case _ if "*" in button:
            return str(eval(d + button))
        case _ if "/" in button:
            return str(eval(d + "/" + button))
        case _:
            return str(int(d + button))


def findNums(i: int, d: str):
    if i == 3:
        return
    for button in xs:
        next = press(d, button)
        nums.add(next)
        findNums(i + 1, next)


nums = set()
findNums(0, "0")
print(sum(int(x) for x in nums))
