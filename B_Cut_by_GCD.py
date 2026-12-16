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
    a, b = mapinput()
    if a == b:
        print(-1)
        return
    ans = None
    for p in range(2, 10**5):
        ea = eb = 0
        x, y = a, b
        while x % p == 0:
            x //= p
            ea += 1
        while y % p == 0:
            y //= p
            eb += 1
        if ea != eb:
            c = p ** (min(ea, eb) + 1)
            if ans is None or c < ans:
                ans = c
    print(ans)

for _ in range(test_cases()):
    solve()