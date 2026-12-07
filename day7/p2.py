
import wafle as wf

from collections import defaultdict
from typing import Callable
from functools import cache

recs = wf.M(open("day7/inp.txt", "r").read().splitlines()) | str.split

computed: dict[str, tuple[int, int]] = {}
depends: dict[tuple[str] | tuple[str, str], dict[str, Callable[[], tuple[int, int]]]] = defaultdict(dict)

canon = lambda a, b: tuple(sorted([a, b]))

def parse_rec(rec: list[str], computed: dict[str, tuple[int, int]] ):
    f = computed
    match rec:
        case [name, "is", "at", coords]:
            x, y = map(int, coords.split(","))
            computed[name] = x, y
        case [name, "is", "between", a, "and", b]:
            a, b = sorted([a, b])

            def forward():
                nonlocal a, b
                w, x = f[a], f[b]
                return (w[0] + x[0]) / 2, (w[1] + x[1]) / 2

            assert name not in depends[(a, b)]
            depends[(a, b)][name] = forward

            def backa():
                nonlocal name, b
                r, x = f[name], f[b]
                return (r[0] * 2 - x[0]), (r[1] * 2 - x[1])

            assert a not in depends[canon(name, b)]
            depends[canon(name, b)][a] = backa

            def backb():
                nonlocal name, a
                r, x = f[name], f[a]
                return (r[0] * 2 - x[0]), (r[1] * 2 - x[1])

            assert b not in depends[canon(name, a)]
            depends[canon(name, a)][b] = backb

        case [name, "is", deltal, "from", a]:
            dx, dy = map(int, deltal.split(","))

            def forward():
                nonlocal dx, dy, a, f
                w = f[a]
                return w[0] + dx, w[1] + dy

            assert name not in depends[(a,)]
            depends[(a,)][name] = forward

            def backward():
                nonlocal dx, dy, a, f
                w = f[name]
                return w[0] - dx, w[1] - dy

            assert a not in depends[(name,)]
            depends[(name,)][a] = backward

        case rest:
            raise AssertionError(rest)

recs |= wf.rpartial(parse_rec, computed)
wf.void(recs)

# Forget top down
# we gotta go bottom up

# maintain a set of computed symbols
# every computed symbol gives way to other
# depends[(a, b)] and depends[(x,)]
# we iterate over keys and check which dependency is satisfied
# depends[key] is a dict of symbols to functions
# you filter those which are computed in this list
# (or assert equal if you really want)
# and then you add that symbol to computed after calling it
# then delete this key

def get_sat(depends, computed):
    for k in depends:
        if k[0] not in computed: continue
        if len(k) > 1 and k[1] not in computed: continue

        return k

    return None

def filter_computed(rels: dict[str, Callable[[], tuple[int, int]]]):
    for k, v in rels.items():
        if k in computed:
            continue
        yield k, v

# while (sat := get_sat(depends, computed)):
#     for name, func in depends[sat].items():
#         if name in computed:
#             assert computed[name] == func()
#         else:
#             computed[name] = func()

#     del depends[sat]

# inject an algebraic variable
# let algebraic variable equal itself
# solve equation
# solve X

import z3


s = z3.Solver()
symbols = {}

while depends:
    while (sat := get_sat(depends, computed)):
        for name, func in depends[sat].items():
            ex = func()
            if name in computed:
                if not isinstance(o := computed[name][0] == ex[0], bool):
                    s.add(o)
                if not isinstance(o := computed[name][1] == ex[1], bool):
                    s.add(o)
            else:
                computed[name] = ex

        del depends[sat]

    try:
        t = next(k for k in depends)
        for h in t:
            if h not in computed:
                h0x, h1y = z3.Reals(f"{h}x {h}y")
                symbols[h] = h0x, h1y
                computed[h] = h0x, h1y
    except StopIteration: pass


print(s, s.check())
print(computed["X"])


clean_s = s
print("Status:", clean_s.check())

if clean_s.check() == z3.sat:
    m = clean_s.model()
    # Evaluate X's symbolic expression using the solved model
    ans_x = m.eval(computed["X"][0], model_completion=True)
    ans_y = m.eval(computed["X"][1], model_completion=True)
    print(f"X = ({ans_x}, {ans_y})")