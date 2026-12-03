from collections import defaultdict
from itertools import combinations, product
from math import comb

import wafle as wf
from wafle.itertools import combine, chain
b = wf.M(open("day3/inp.txt", "r").read().splitlines()) >= list

board = wf.M(open("day3/ex.txt", "r").read().splitlines()) | list >= list

L = len(b[0])
H = len(b)

indices = lambda x: filter(lambda ic: ic[1] == "#", enumerate(x))

itrb = wf.M(b)
itrb |= indices
itrb |= wf.M
itrb |= lambda m: (m | (lambda c: c[0]))
# itrb |= combine(2)
itrb = itrb > enumerate
itrb |= lambda p: (wf.M(p[1]) | (lambda i: (p[0], i)))
itrb = itrb > chain.from_iterable

h = list(itrb)

def dist(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

LIM = min(L, H)

dmap = defaultdict(lambda: defaultdict(set))

for a, b in combinations(h, 2):
    d = dist(a, b)
    if d > LIM: continue
    dvl = dmap[d]
    dvl[a].add(b)
    dvl[b].add(a)

# now we have all sides
# now we must assemble squares
# (a -> b -> c -> d -> a) is the chain we must form

# for a: b or c, and many other exist
# for d: b or c and many other exit
# so for distance d we have connections
# our job is to count cycles of length 4
# for every comb2 in a adjacency if there sets have a common vertice then that is a square

# in every side set we gotta track visited
# if we found abcda
# then disconnect b to a, c to a,
# since a must be a part of cycle anyway
# ab and ac, we know from that there is exactly only one 4th vertice

def delta(a, b):
    return a[0] - b[0], a[1] - b[1]

def add(a, b):
    return a[0] + b[0], a[1] + b[1]

def fourthvec(a, b, c):
    ab = delta(b, a)
    return add(c, ab)

def ortho(ax, ay, bx, by):
    return ((ax * -1 == by) and (ay == bx)) or ((ax == by) and (ay * -1 == bx))

sqaures = set()
def fsq(node, dvl, visited):
    lans = 0
    for b, c in combinations(dvl[node], 2):
        if b in visited or c in visited: continue
        # ab and ac have something in common
        # they are swaps
        ab = delta(node,b)
        ac = delta(node,c)
        if not ortho(*ab, *ac): continue
        f = fourthvec(node, b, c)
        # print(f, dvl[b] & dvl[c])
        if node != f and f not in visited and f in dvl[b] and f in dvl[c]: # 4th vertice exists
            # sq = tuple(sorted((node, b, c, f)))
            # if sq in sqaures:
                # print(ab, ac, node, b, c, f)
                # print("DUPLICATE:", file=fp)
            # sqaures.add(sq)
            # printsq("@", node, b, c, f)
            lans += 1

    visited.add(node)
    return lans

fp = open("debug.txt", "w")
def printsq(*args):
    global fp
    for v in args[1:]:
        board[v[0]][v[1]] = args[0]

    print(args[1], tuple(sorted(args[1:])), file=fp)
    for row in board:
        print("".join(row), file=fp)

    print(file=fp)
    for v in args[1:]:
        board[v[0]][v[1]] = "#"

ans = 0
for d, dvl in dmap.items():
    visited = set()
    for node in dvl:
        # print(d, node, len(dvl[node]))
        ans += fsq(node, dvl, visited)

print(ans, len(sqaures))
