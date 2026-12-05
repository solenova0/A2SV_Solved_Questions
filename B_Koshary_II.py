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
    x, k = mapinput()
    # pair = k // 2
    # rem = k % 2

    # minn = 3 * pair + 3 * rem
    # maxx = 5 * pair + 3 * rem

    # if minn <= x <= maxx:
    #     print("YES")
    # else:
    #     print("NO")


    lo = 3 * (k // 2) + (k % 2)
    hi = 5 * (k // 2) + 3 * (k % 2)

    if lo <= x <= hi:
        print("YES")
    else:
        print("NO")



for _ in range(test_cases()):
    solve()