
def bksp(x: int):
    return x // 10

def oct_(x: int):
    return int(oct(x)[2:])

def mkappen(c: int):
    def appener(x: int):
        nonlocal c
        return x * 10 + c
    return appener

def mkreplace(a: str, b: str):
    def repper(x: int):
        return int(str(x).replace(a, b))
    return repper

def mkmul(c: int):
    def mul(x: int):
        return c * x
    return mul

def mkdiv(c: int):
    def div(x: int):
        return x // c
    return div


def mkbutton(defination: str):
    stripped = defination.strip()[1:-1]
    match stripped:
        case "oct":
            return oct_
        case "bksp":
            return bksp

    try:
        return mkappen(int(stripped))
    except ValueError:
        pass

    if stripped[0] == "*":
        return mkmul(int(stripped[1:]))

    if stripped[0] == "/":
        return mkdiv(int(stripped[1:]))

    return mkreplace(stripped[:stripped.index("-")], stripped[stripped.index(">")+1:])

import wafle as wf

defs = wf.M(open("day5/inp.txt", "r").read().split()) >= list
buttons = wf.M(defs) | mkbutton >= list

lk = dict(zip(defs, buttons))

def find_reachable(init: set[int]):
    nxt = set()
    for i in init:
        for b in buttons:
            nxt.add(b(i))
    return nxt

# "bksp bksp action" will ensure that final set has all aribitrary depth numbers
def find_sum_reachable(depth: int, init: set[int]):
    if depth == 0:
        return sum(init)

    nxt = find_reachable(init)

    return find_sum_reachable(depth - 1, nxt)

print(find_sum_reachable(3, {0}))

LIM = 9999

init = {}
nxt = {0}
while len(init) != len(nxt):
    print(len(init), len(nxt))
    init = nxt
    nxt = set()
    for i in init:
        for b in buttons:
            w = b(i)
            if w > LIM:
                nxt.add(i)
            else:
                nxt.add(w)

if init != nxt:
    raise 1

print(sum(nxt))