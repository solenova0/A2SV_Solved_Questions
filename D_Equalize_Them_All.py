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

    cnt = Counter(a)
    val = max(cnt, key=cnt.get)
    pos = a.index(val)

    ans = []

    for i in range(pos - 1, -1, -1):
        if a[i] == val:
            continue

        t = 1 if a[i] < val else 2
        ans.append((t, i + 1, i + 2))
        a[i] = val

    for i in range(pos + 1, n):
        if a[i] == val:
            continue

        t = 1 if a[i] < val else 2
        ans.append((t, i + 1, i))
        a[i] = val

    print(len(ans))
    for op in ans:
        print(*op)
for _ in range(test_cases(1)):
    solve()