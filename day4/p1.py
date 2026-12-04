
from math import ceil

import wafle as wf

def updateuk(root: list[str], b):
    for i, c in enumerate(b):
        if c == "?": continue # accept anything
        if root[i] == "?":
            root[i] = c # wave function collapse
            continue
        if root[i] != c:
            return False
    return True

def ccp(s, p): # run a register machine with p registers
    root = list(s[:p])
    for part in wf.mrange(p, ceil(len(s) / p) * p, p) | (lambda x: s[x:x+p]):
        # print(part)
        if not updateuk(root, part): return False
    print(root, s)
    return True

def cc(s): # run all possible register machines and see which one accepts
    for i in range(1, len(s)):
        if ccp(s, i): return i
    return len(s)

# ccp("1234567", 3)

# print(cc("rgbrgbrgbr"))
# print(cc("???"))
# print(cc("?rv"))
# print(cc("o??v???y"))
# print(cc("??bg?v??"))

ans = wf.M(open("day4/inp.txt", "r").read().splitlines()) | cc >= sum
print(ans)

# print(cc("rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"))
string = open("day4/inp.txt", "r").read().strip().replace("\n", "")
# print(string)
print(cc(string))