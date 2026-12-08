
from math import ceil, sqrt


ss, pss, pls = open("day8/inp.txt", "r").read().splitlines()

seed = ss.split()[-1].strip()
start = int(pss.split()[-1])
pl = int(pls.split()[-1])
ls = len(seed)

# print(seed, start, pl)
# this part1 is asking us to find
# string at arbitrary lens
# I notice that password length is unusually small
# I can go char by char
# xyz is seed
# then xyz1
# then xyz122
# then xyz122333
# basically we keep adding,
# we can figure out the step number this index exists in

# the example asks for index 60, which is actually 59 index

endindexincl = start + pl - 1 # since pl 1 should add 0

# if your lookup index is above seed
# then lets try to find that index in previous step
# we gotta find the current step
# we map intervals the size of step
# so if we know the step, we can go to the previous step

# n letters from seed first
# if i < n: step = 0, index = i
# extra = i - n + 1
# if i is n then notice we are asking what step has already added this many
# step 1 - 1
# 2 - 122 - 3
# 3 - 122333 - 6
# 4 - 10
# n-1 -> (n-1)*n // 2
# n -> n(n+1) // 2
# our answers now
# extra - step
# 1 - 1
# 2 - 2
# 3 - 2
# 4,5,6 - 3
# 7,8,9,10 - 4
# we are solving biggest n such that n(n-1) < 2 * extra
# and smallest n such that n * (n + 1) >= 2 * extra
# trick
# (step) * (step + 1) // 2 == extra
# think about solutions for step
# step is obviously gonna be real
# and step is guaranteed to be a lil bit towards the ans
# so ceil the positive root

# x^2 + x - 2 * extra == 0
# x = (-1 + sqrt(1 + 8 * extra)) / 2

def find_step(i: int):
    if i < ls: return 0
    extra = i - ls + 1
    root = (-1 + sqrt(1 + 8 * extra)) / 2
    ans = ceil(root)

    too_high = not (ans * (ans - 1) < (2 * extra))
    too_low  = not (ans * (ans + 1) >= (2 * extra))

    assert not too_high and not too_low, "Error lims exceeding"
    return ans - too_high + too_low

# we know the step
# now we know original
# index is in [step - 1, step - 1 + step - 1] (inlcusive btw)
# map it to [0, step - 1]
# the original residual (wrt the start for this step)
# is mapped reverted
# eg
# [0, 1] is mapped to [1, 2]
# this is basically saying that step 2 always picks 1, 2 original index
# but its also flipped so
# so find complement in step base
# (residual - 1) % step
# take this value and map it back to original index

def find_prev_step(i: int):
    step = find_step(i)
    if step == 0: return i

    extra = i - ls + 1
    residual = extra - (step * (step - 1) // 2) - 1
    complement = (step - 1) - residual # do the reversing
    # print(i, step, residual, complement)

    # 0 goes to step - 1
    # so
    return complement + step - 1

def original(i: int):
    assert i >= 0, "wth"
    while i >= ls:
        i = find_prev_step(i)
    assert i >= 0, "resolved is neg?"
    return seed[i]

def getpos(pos: int):
    return original(pos - 1)

def getsubstr(posstart: int, n: int):
    ans = ""
    for pos in range(posstart, posstart + n):
        ans += getpos(pos)
    return ans

ans = getsubstr(start, pl)
print(ans)
# print(start)
# print(getpos(5), getpos(1), getpos(6), getpos(7), getpos(60))
# print(getpos(60), find_prev_step(59))
# for i in [1, 2, 3, ls, ls+1, ls+2, ls+3, 59, 17, 5]:
#     print("Poser:", i, "OG: ", find_prev_step(i))
#     print("=" * 20)

start = 100000000000000 + start
ans = getsubstr(start, pl)
print(ans)
