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
INF = 10**9

def solve():
    n = num()
    a = arr()

    u = 0
    for v in a:
        u |= v

    dp = [INF] * 128
    dp[0] = 0

    for v in a:
        for m in range(128):
            dp[m | v] = min(dp[m | v], dp[m] + 1)

    ans = 0

    for b in range(7):
        x = 0
        cnt = 0

        for v in a:
            if (v >> b) & 1:
                x |= v
                cnt += 1

        if not cnt:
            continue

        for m in range(128):
            if (dp[m] < INF and
                not ((m >> b) & 1) and
                ((x | m) >> (b + 1)) == (u >> (b + 1))):

                ans = max(ans, n - cnt - dp[m])

    print(ans)


for _ in range(test_cases()):
    solve()