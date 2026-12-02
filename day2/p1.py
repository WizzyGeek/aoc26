from functools import reduce
from itertools import count

from wafle import M

valmap = dict(zip("vbgyor"[::-1], count(1)))

d = M(open("day2/inp.txt", "r").read()).p(lambda c: valmap[c])

s, p = d.reduce(lambda sndp, val: ((nval := (sndp[0] + (val - sndp[1] - 1) % 6) + 1), nval % 6 + 1), (0, 1))

print(s)

