# figure out dimensions
# pick any corner degree 2
# follow every node degre 3
# you will end up on 2 other degre 2
# note distance to each
# gives you length and breadth

# all nodes at manhattan distance (L+B) / 2
# give cadidates
# although midpoint is equidistant from all corners
# go over min(L, B) nodes at specified distance
# after getting a node
# check it's minimum distance to another corner

# no wait!
# mid points on edges
# take their edge adjacents (degree <= 3)
# for the mid point it has 1 node down, other are edges
# the adjacent down are also tracked
# now they are in a grid
# assume this is a part of a way bigger grid
# 4--9--2
# |  |  |
# 1--6--5
# |  |  |
# 3--8--7
# 492
# 9 nominates 6
# 4 and 2 have no choice but to nominate 1 and 5
# since only 1 and 5 are both adjacent to 6
# giving 1, 6, 5
# this gives us a simple D time algorithm to go down D units from an edge

# so we only need to go find dim
# and then navigate to midpoint

# is there a more direct algo or faster algo?
# imagine being able to go both right and down
# then you would be able to go to midpoint
# in the same code as finding the dim
# so asymptotically directness doesn't give any improvements
# and needs more info to be tracked
# so this is optimal
# and our bottleneck in parsing the graph

from collections import defaultdict
from itertools import repeat, starmap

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

void(starmap(addedgedef, zip(repeat(graph), open("day6/ex.txt", "r").read().splitlines())))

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

def find_edge_len_and_midpoint(graph, node: int, prev: int):
    assert len(graph[node]) <= 3 and len(graph[prev]) <= 3
    fast = slow = (node, prev)
    ans = 0
    a = 0
    while len(adj := graph[fast[0]]) != 2:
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

def godown(graph, l: int, mid: int, r: int, prevmid: int | None):
    ladj = graph[l]
    radj = graph[r]
    madj = graph[mid]

    cand, = madj - {l, r, prevmid}

    cadj = graph[cand]
    nl, = (cadj & ladj) - {mid}
    nr, = cadj & radj - {mid}

    return nl, cand, nr, mid

def godowni(graph, mid: int, i: int):
    madj = graph[mid]
    # doesn't matter if flipped
    # and an implicit assertion that height of grid is not 1!
    l, r = filter(lambda x: len(graph[x]) <= 3, madj)

    head = (l, mid, r, None)
    for _ in range(i):
        head = godown(graph, *head)

    return head

print(godowni(graph, ml[0], B // 2))
