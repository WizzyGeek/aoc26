import wafle as wf
from wafle.itertools import combine
b = wf.M(open("day3/inp.txt", "r").read().splitlines()) >= list

L = len(b[0])
H = len(b)

indices = lambda x: filter(lambda ic: ic[1] == "#", enumerate(x))

itrb = wf.M(b)
itrb |= indices
itrb |= wf.M
itrb |= lambda m: (m | (lambda c: c[0]))
itrb |= combine(2)
itrb = itrb > enumerate
itrb |= lambda p: (wf.M(p[1]) | wf.star(lambda x, y: ((w := p[0] + y - x) < H) and "." not in b[w][x:y+1:y-x]) >= sum)
ans = itrb >= sum


print(ans)