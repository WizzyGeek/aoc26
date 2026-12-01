from functools import reduce
import operator

import wafle as wf
from collections import Counter

a = wf.M(open("day1/inp.txt", "r").read().splitlines())
a |= int

c = a >= Counter

part = 2
top = sorted(c.items(), key=(lambda x: x[1]), reverse=(part == 1)) >= wf.mapper
top = top.m(lambda x: x[0]).c(list)

print(reduce(operator.mul, top[:3], 1))