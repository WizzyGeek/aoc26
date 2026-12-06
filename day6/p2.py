from collections import defaultdict
from itertools import repeat, starmap
from pprint import pprint

from wafle import void


graph = defaultdict(set)

def addedgerec(graph, a: int, b: list[int]):
    for c in b:
        graph[a].add(c)
        graph[c].add(a)

def parseedgedef(line: str):
    node, adj = line.split("-")
    adjl = adj.split(",")
    return int(node), list(map(int, adjl))

def addedgedef(graph, line: str):
    addedgerec(graph, *parseedgedef(line))

void(starmap(addedgedef, zip(repeat(graph), open("day6/inp.txt", "r").read().splitlines())))

def delnode(graph, i: int):
    for k in graph[i]:
        graph[k].remove(i)
    del graph[i]

def delnodes (graph, Is: list[int]):
    for i in Is:
        delnode(graph, i)

# graph parsing is done
# part 2 is an afine transform
# solve for affine transform
# apply to 2026
# I need to find coordinates for 2026, 1, 2, 3
# I need to be able to track going right and down
# but the positions are not clear
# I need to iterate over the graph ltr and then down
# essentially assigning every node co-ordinates anyway
# So I will fold the entire grpah into a list

def nextedge(graph, node: int, prev: int):
    # if adj is None: adj = graph[node]
    cand = None
    for i in graph[node]:
        if i == prev: continue
        if len(graph[i]) > 3: continue
        cand = i
        break
    else:
        raise AssertionError(node, graph[node], prev, "No next edge node found")
    return cand, node

def nextedges(graph, node: int, prev: int):
    for i in graph[node]:
        if i == prev: continue
        if len(graph[i]) > 3: continue
        yield i
    # else:
    #     raise AssertionError(node, graph[node], prev, "No next edge node found")

def find_edge_len_and_midpoint(graph, node: int, prev: int):
    assert len(graph[node]) <= 3 and len(graph[prev]) <= 3
    fast = slow = (node, prev)
    ans = 0
    a = 0
    while len(graph[fast[0]]) != 2:
        fast = nextedge(graph, *fast)
        if a:
            slow = nextedge(graph, *slow)
        a = (a + 1) % 2
        ans += 1
    return ans, slow

def find_edge_lens_and_mids(graph: dict):
    node = None
    for k, v in graph.items():
        if len(v) == 2:
            node = k
            break
    else:
        raise AssertionError("Nothing")

    edges = graph[node]
    a, b = map(lambda i: find_edge_len_and_midpoint(graph, i, node), edges)
    # print(l, b)
    return a[0] + 1, a[1], b[0] + 1, b[1]

L, ml, B, mb = find_edge_lens_and_mids(graph)

node = None
for k, v in graph.items():
    if len(v) == 2:
        node = k
        break
else:
    raise AssertionError("Nothing")

print(node) # our origin
r, d = graph[node]
# d is the next node
# r is edge, with cost L
def _path_to_vertice_cost(graph, prev: int, source: int, cost: int, vert_deg: int, visited: set[int]):
    if cost == 0:
        if len(graph[source]) == vert_deg:
            return [source]
        return None

    for nv in nextedges(graph, source, prev):
        if nv in visited: continue
        visited.add(nv)
        p = _path_to_vertice_cost(graph, source, nv, cost - 1, vert_deg, visited)
        visited.remove(nv)
        if p:
            return [source] + p
    else:
        return None

def path_to_vertice_cost(graph, prev: int, source: int, cost: int, vert_deg: int):
    p = _path_to_vertice_cost(graph, prev, source, cost, vert_deg, {prev, source})
    if not p:
        print(graph[prev], graph[source], alledges[0], len(lgraph), len(lgraph[0]))
        s = open("debug.txt", "w")
        pprint(graph, stream=s)
        pprint(lgraph, stream=s)
        pprint(alledges, stream=s)
        raise AssertionError(1234)
    return [prev] + p

# list of nodes to use
allnodes = path_to_vertice_cost(graph, node, d, L - 1, 2)
allnodess = set(allnodes)
alledgen = list(map(lambda n: next(iter(graph[n] - allnodess)), allnodes))

for n, e in zip(allnodes, alledgen):
    assert e in graph[n]
alledges = list(zip(allnodes, alledgen))
# print(allnodes, alledges)

# print(path_to_vertice_cost(graph, node, r))
def addrow(graph, lgraph, source, edgen):
    lgraph.append(path_to_vertice_cost(graph, source, edgen, L - 1, len(graph[source])))
    delnodes(graph, lgraph[-1])

def makelgraph(graph, lgraph, alledges):
    while alledges:
        # print("=" * 10)
        # print(alledges[0])
        # if alledges[0] == (225, 1507):
            # print(graph)
        addrow(graph, lgraph, *alledges[0])
        alledges.pop(0)

lgraph = []
# makelgraph(graph, lgraph, alledges)
# print(lgraph)
import json

lgraph = json.load(open("day6/lgraph.txt"))

def index(i: int, l: list[list[int]]):
    for y, row in enumerate(l):
        try:
            return y, row.index(i)
        except ValueError: continue

idc = []
for i in (1, 2, 3):
    print(w:=index(i, lgraph))
    idc.append(w)

#f(x, y) -> ax + by + c, dx + ey + f
# 27a + 36y + c - 47 = 0
# 27d + 36e + f = 30
# so on and so forth for every point
# print(lgraph[20][20])

m3 = [
    (47, 30),
    (29, 59),
    (56, 35)
]

import numpy as np

src = np.array(idc, dtype=float)
dst = np.array(m3, dtype=float)  # [(47, 30), (29, 59), (56, 35)]

A = np.hstack([src, np.ones((len(src), 1))])
params = np.linalg.solve(A, dst)

(a, b, c), (d, e, f) = params.T
print(f"x' = {a:.4f}x + {b:.4f}y + {c:.4f}")
print(f"y' = {d:.4f}x + {e:.4f}y + {f:.4f}")

pt = np.array([*index(2026, lgraph), 1], dtype=float)
transformed_pt = pt @ params

print(tuple(transformed_pt))