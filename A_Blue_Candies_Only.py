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
    s = word()

    v = -10**9
    dp = [v] * (n + 1)
    dp[0] = 0

    for i in range(1, n + 1):
        for j in range(i):
            if dp[j] == v:
                continue

            seg = s[j:i]

            if seg not in ("R", "BB", "BRB"):
                dp[i] = max(dp[i], dp[j] + 1)

    print(dp[n])


for _ in range(test_cases()):
    solve()