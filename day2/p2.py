from collections import Counter
from functools import reduce
from itertools import count

from wafle import M

valmap = dict(zip("vbgyor"[::-1], count(1)))
# open("day2/inp.txt", "r").read()
d = M(open("day2/inp.txt", "r").read()).p(lambda c: valmap[c])

d = sorted(Counter(d).items(), key=lambda x: (x[0] - 2) % 6)
# s, p = reduce(lambda sndp, val: ((nval := (sndp[0] + (val[0] - sndp[1] - 1) % 6) + 1), nval % 6 + 1), d, (0, 1))

#   r o y g b v
# r 6 1 2 3 4 5 -> x - 2 mod 6 + 1
# o 5 6 1 2 3 4 -> x - 3 mod 6 + 1
# y 4 5 6 1 2 3 -> x - 4 mod 6 + 1
# g 3 4 5 6 1 2 -> x - 5 mod 6 + 1
# b 2 3 4 5 6 1 -> x - 0 mod 6 + 1
# v 1 2 3 4 5 6 -> x - 1 mod 6 + 1
# print(d)

s = 0
phase = 1
while d:
    val, freq = d.pop(-1)
    s = s + (1 + (val - phase - 1) % 6) + (freq - 1) * 6
    d.sort(key=lambda x: (x[0] - ((phase + 1) % 6)) % 6)
    phase = s % 6 + 1

print(s)
