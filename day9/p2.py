from itertools import combinations
import operator
import re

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

symsset = {
    ub(2 << i):
        set(
            v for v in syms.values() if v & (2 << i)
        )
    for i in range(0, 8, 2)
}

symsset[ub(0)] = set(v for v in syms.values() if 2 in ub(v))

def try_collapse(s: int):
    t = ub(s)
    ct = tuple(map(conc.__getitem__, t))
    if ct in t2symbp:
        return ct
    et = tuple(map(ehh.__getitem__, t))
    if et in t2symbp:
        return et
    return None

def valid_cands(s: int):
    inc = ub(s)
    concconns = tuple(map(conc.__getitem__, inc))
    if concconns not in symsset:
        return ()
    # filter out pipes whose arm (2) points into a blocked wall/closed neighbor (0)
    return [
        w for w in symsset[concconns]
        if all(not (p == 2 and i == 0) for i, p in zip(inc, ub(w)))
    ]

d = wf.M(open("day9/inp.txt", "r").read().splitlines())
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

def get_connected(s: int):
    t = ub(s)
    return tuple(map(conc.__getitem__, t))

def get_connected_t(t):
    return tuple(map(conc.__getitem__, t))


# Disjoin Set union + backtracking dfs

pd = wf.M(board_)
pd |= wf.M
pd = pd > enumerate
@pd.map
@wf.star
def pd(i, m):
    m = m > enumerate
    m |= lambda je: (i, je[0])
    return m >= list

parent_ = pd >= list
parent = np.array(parent_)
rank = np.zeros(parent.shape[:-1], dtype=int)

def find(a):
    i = 0
    while np.any(parent[a] != a):
        assert i < 141 * 141 + 2, "Fishy"
        a = tuple(parent[a])
        i += 1
        # print(a, parent[a], np.any(parent[a] != a))
    return a

def union(a, b):
    pa, pb = find(a), find(b)
    ranka = rank[pa]
    rankb = rank[pb]

    if ranka < rankb:
        ranka, rankb = rankb, ranka
        a, b, pa, pb = b, a, pb, pa

    oranka = ranka
    if ranka == rankb and pa != pb:
        ranka = ranka + 1

    rank[pa] = ranka
    parent[pb] = pa
    return oranka, pa, pb # return info to undo this union

def connected(a, b):
    return find(a) == find(b)

def undo_union(receipt):
    oranka, pa, pb = receipt
    rank[tuple(pa)] = oranka
    parent[tuple(pb)] = pb

# union pre-existing pipes first
for i in range(1, LIMY):
    for j in range(1, LIMX):
        if board[i, j] not in (0, 85):
            pos = t2c(i, j)
            for flag, direction in zip(ub(int(board[i, j])), vecs):
                if flag == 2 and board[posd := c2t(pos + direction)] not in (0, 85):
                    union(posd, (i, j))


def deduce(board, receipts=None):
    done = 0
    for i in range(1, LIMY):
        for j in range(1, LIMX):
            if board[i, j] != 85: continue
            pos = t2c(i, j)
            v = wf.M(vecs) | (lambda x: pos + x) | c2t | board.__getitem__
            s = get_incoming(v)
            # print(s, ub(s), i, j)
            if w := try_collapse(s):
                board[i,j] = b(*w)
                for flag, direction in zip(get_connected_t(w), vecs):
                    if flag == 2 and board[posd := c2t(pos + direction)] != 85:
                        op = union(posd, c2t(pos))
                        if receipts is not None:
                            receipts.append(op)
                done += 1

    return done

while deduce(board): pass

def calc_cost():
    ans = 0
    for i in range(1, LIMY):
        for j in range(1, LIMX):
            ans += syms2c[board[i,j]] * (1 + (i - 1) + (j - 1) * 1000)
    return ans


print_board()
print(calc_cost())

# print(rank, parent)

unknowns = [
    (i, j)
    for i in range(1, LIMY)
    for j in range(1, LIMX)
    if board[i, j] == 85
]

def undo(receipts):
    while receipts:
        if len(r := receipts.pop()) > 2:
            undo_union(r)
        else:
            board[r] = 85

def dfs(focus=None):
    receipts = []
    while True:
        best_cell = None
        best_s = None
        best_score = 999

        if focus is not None and board[focus] == 85:
            i, j = focus
            pos = t2c(i, j)
            v = wf.M(vecs) | (lambda x: pos + x) | c2t | board.__getitem__
            s = get_incoming(v)
            conn = get_connected(s)
            if sum(1 for c in conn if c != 0) > 2:
                undo(receipts)
                return
            best_cell = (i, j)
            best_s = s
            best_score = 0 if try_collapse(s) else len(valid_cands(s))
            if best_score == 0 and not try_collapse(s):
                undo(receipts)
                return
        else:
            for i, j in unknowns:
                if board[i, j] != 85: continue
                pos = t2c(i, j)
                v = wf.M(vecs) | (lambda x: pos + x) | c2t | board.__getitem__
                s = get_incoming(v)
                conn = get_connected(s)
                if sum(1 for c in conn if c != 0) > 2:
                    undo(receipts)
                    return

                if try_collapse(s):
                    best_cell = (i, j)
                    best_s = s
                    best_score = 0
                    break

                cands = valid_cands(s)
                if not cands:
                    undo(receipts)
                    return

                if len(cands) < best_score:
                    best_score = len(cands)
                    best_cell = (i, j)
                    best_s = s

        if best_cell is None:
            print_board()
            print(calc_cost())
            raise SystemExit(0)

        i, j = best_cell
        pos = t2c(i, j)
        s = best_s

        if w := try_collapse(s):
            dirs = wf.M(filter(lambda fd: fd[0] == 2, zip(get_connected_t(w), vecs))) | (lambda x: pos + x[1])
            for posa, posb in combinations(dirs, 2):
                if connected(c2t(posa), c2t(posb)):
                    if np.count_nonzero(board == 85) > 1:
                        undo(receipts)
                        return # no point we collapsed to a cycle
                    else:
                        board[i, j] = b(*w)
                        print_board()
                        print("yo", calc_cost())
                        raise SystemExit(0)

            board[i, j] = b(*w)
            receipts.append((i, j))
            next_focus = None
            for flag, direction in zip(get_connected_t(w), vecs):
                if flag == 2:
                    posd = c2t(pos + direction)
                    if board[posd] != 85:
                        op = union(posd, (i, j))
                        receipts.append(op)
                    else:
                        next_focus = posd
            focus = next_focus
        else:
            receiptsb = []
            cands = valid_cands(s)
            if not cands:
                undo(receipts)
                return

            for w in cands:
                dirs = [c2t(pos + direction) for flag, direction in zip(get_connected(w), vecs) if flag == 2]
                if np.count_nonzero(board == 85) > 1 and any(connected(a, b) for a, b in combinations(dirs, 2)):
                    continue

                board[i, j] = w
                receiptsb.append((i, j))
                next_focus = None
                for posd in dirs:
                    if board[posd] != 85:
                        op = union(posd, (i, j))
                        receiptsb.append(op)
                    else:
                        next_focus = posd
                dfs(next_focus)
                undo(receiptsb)

            undo(receipts)
            return

dfs()
print(symsset)
