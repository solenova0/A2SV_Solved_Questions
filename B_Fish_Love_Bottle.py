import sys, math, itertools, heapq
from collections import Counter, defaultdict, deque
from bisect import bisect_left, bisect_right
from functools import cmp_to_key
from operator import itemgetter
from random import randint

input = sys.stdin.readline

intinput  = lambda: int(input())
strinput  = lambda: input().strip()
listinput = lambda: list(map(int, input().split()))
tupleinput= lambda: tuple(map(int, input().split()))
mapinput  = lambda: map(int, input().split())
matrixintinput = lambda n: [listinput() for _ in range(n)]
matrixstrinput = lambda n: [input().split() for _ in range(n)]

num, arr, word = intinput, listinput, strinput
words = lambda: input().split()

yn = lambda c: "YES" if c else "NO"

RANDOM = randint(1, 2**32 - 1)
xor = lambda x: x ^ RANDOM

test_cases = lambda d=0: intinput() if d == 0 else d

def solve():
    k, m, l1, r1, l2, r2 = mapinput()
    v = 10**18
    if k < l1 + 1:
        wz = "Cat"
    else:
        e = l2 - l1 + 1
        catOut = v if e <= 0 else m // e

        g = l1 + 1 - l2
        fishOut = v if g <= 0 else (k - l1 - 1) // g + 1
        wz = "Fish" if catOut < fishOut else "Cat"

    print(wz)


for _ in range(test_cases()):
    solve()