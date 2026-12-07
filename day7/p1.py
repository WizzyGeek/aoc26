
import wafle as wf

from collections import defaultdict
from typing import Callable
from functools import cache

recs = wf.M(open("day7/inp.txt", "r").read().splitlines()) | str.split

defs = {}
rhsbet = {}
rhsdelt = {}

def parse_rec(rec: list[str], defs: dict[str, Callable[[], tuple[int, int]]]):
    match rec:
        case [name, "is", "at", coords]:
            x, y = map(int, coords.split(","))
            def eq():
                return x, y

            defs[name] = eq
        case [name, "is", "between", a, "and", b]:
            rhsbet[a] = rec
            rhsbet[b] = rec

            @cache
            def bet():
                nonlocal a, b, defs
                x, y = defs[a]()
                u, v = defs[b]()
                return (x + u) // 2, (y + v) // 2

            defs[name] = bet

        case [name, "is", deltal, "from", a]:
            rhsdelt[a] = rec
            dx, dy = map(int, deltal.split(","))
            @cache
            def delta():
                nonlocal a, dx, dy, defs
                x, y = defs[a]()
                return (x + dx, y + dy)

            defs[name] = delta

        case rest:
            raise AssertionError(rest)

def remove_def_name(rhs, defs):
    to_remove = set()
    for k in rhs:
        if k in defs:
            to_remove.add(k)

    # print("PTSGWK" in to_remove, "PTSGWK" in defs)
    for k in to_remove:
        del rhs[k]

recs |= wf.rpartial(parse_rec, defs)
wf.void(recs)

remove_def_name(rhsbet, defs)
remove_def_name(rhsdelt, defs)

for k, v in rhsdelt.items():
    assert v[0] in defs, (k, v)

for k, v in rhsbet.items():
    assert v[-1] != v[-3], (k, v)
    assert k in rhsdelt or k in rhsbet
    other = v[-3] if k == v[-1] else v[-1]
    assert other in defs or other in rhsbet
    # This is False
    # assert not (v[-1] in rhsbet and v[-3] in rhsbet), (k, v)
    # assert v[-1] in defs or v[-3] in defs, (k, v)

def parse_bet_int(rec: list[str], name: str, defs: dict):
    ret = rec[-1]
    @cache
    def calc_key():
        nonlocal defs
        defs[ret]

print(",".join(map(str, defs["SHOVEL"]())))
# print(",".join(map(str, defs["X"]())))