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
    n = num()
    a = arr()

    # dp = {a[0]}
    # ans = a[0]

    # for i in range(1, n):
    #     ndp = set()

    #     for s in dp:
    #         x = a[i]

    #         ndp.add(s + x - s)  
    #         ndp.add(s + x)      
    #         ndp.add(s + x + s)  

    #         ans = max(ans, x - s, x, x + s)

    #     dp = ndp
    lo = hi = ans = a[0]

    for i in range(1, n):
        x = a[i]
        ans = max(ans, x + abs(lo), x + abs(hi))

        new_lo = min(x, lo + x, 2 * lo + x)
        new_hi = max(x, hi + x, 2 * hi + x)
        lo, hi = new_lo, new_hi

    print(ans)

for _ in range(test_cases()):
    solve()