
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
    n = intinput()
    a = arr()

    p = [0] * (n + 1)

    for i in range(1, n + 1):
        p[i] = p[i - 1] + a[i - 1]

    total = p[n]
    target = total + 1

    cnt = defaultdict(int)
    ans = 0

    for j in range(2, n):
        cnt[p[j - 1]] += 1

        y = total - p[j] + 1

        if target == 0:
            if y == 0:
                ans += j - 1
            else:
                ans += cnt[-1]
        else:
            if y != 0 and target % y == 0:
                ans += cnt[target // y - 1]

    print(ans)


for _ in range(test_cases()):
    solve()
