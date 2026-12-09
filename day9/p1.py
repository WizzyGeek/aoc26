import operator

import numpy as np
import wafle as wf

# # is all false
# - is left true right true
# | is up and down true
# 7 is left and down
# F is right down
# . is all true lol


def c2t(c: complex):
    return int(c.real), int(c.imag)

t2c = complex

def b(a, b, c, d):
    return (((((a << 2) | b) << 2) | c) << 2) | d

# left, right, up, down bools
syms = {
    "#": b(0, 0, 0, 0),
    "|": b(0, 0, 2, 2),
    "-": b(2, 2, 0, 0),
    "7": b(2, 0, 0, 2),
    "F": b(0, 2, 0, 2),
    "L": b(0, 2, 2, 0),
    "J": b(2, 0, 2, 0),
    ".": b(1, 1, 1, 1),
}

bp2s = {v: k for k, v in syms.items()}

syms2c = {
    syms[k]: v for k, v in {
        "#": 0,
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
        ".": 0,
    }.items()
}

def _ub(s: int):
    for _ in range(4):
        yield s & 3
        s = s >> 2

def ub(s: int):
    return tuple(reversed(list(_ub(s))))

t2symbp = {
    ub(v) for k, v in syms.items() if k not in (".", "#")
}
conc = (0, 0, 2)
ehh = (0, 2, 2)

def try_collapse(s: int):
    t = ub(s)
    ct = tuple(map(conc.__getitem__, t))
    if ct in t2symbp:
        return ct
    et = tuple(map(ehh.__getitem__, t))
    if et in t2symbp:
        return et
    return None

d = wf.M(open("day9/ex.txt", "r").read().splitlines())
d |= str.strip
d |= wf.M
@d.map
def d(m):
    m |= syms.get
    r = m >= list
    r = [syms["#"]] + r + [syms["#"]]
    return r
_pb = d >= list

board_ = [[syms["#"]] * len(_pb[0])] + _pb + [[syms["#"]] * len(_pb[0])]
board = np.array(board_, dtype=int)
# print(board)

LIMY = len(board_) - 1
LIMX = len(board_[0]) - 1

vecs = -1j, 1j, -1, 1

def print_board():
    for row in board:
        for elem in row:
            print(bp2s[elem], end="")
        print("")
    print()

def get_incoming(itr):
    t = tuple(itr)
    return ((t[0] & (3 << 4)) << 2) | ((t[1] & (3 << 6)) >> 2) | ((t[2] & 3) << 2) | ((t[3] & (3 << 2)) >> 2)

def deduce(board):
    done = 0
    for i in range(1, LIMY):
        for j in range(1, LIMX):
            if board[i, j] != 85: continue
            pos = t2c(i, j)
            v = wf.M(vecs) | (lambda x: pos + x) | c2t | board.__getitem__
            s = get_incoming(v)
            if w := try_collapse(s):
                board[i,j] = b(*w)
                done += 1

    return done

while deduce(board): pass

ans = 0
for i in range(1, LIMY):
    for j in range(1, LIMX):
        ans += syms2c[board[i,j]] * (1 + (i - 1) + (j - 1) * 1000)

print_board()
print(ans)
