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
    def total(k):
        s = 0
        for size in range(1, k + 1):
            s += size * (k // size)
        return s

    l = 1
    r = n
    while l < r:
        mid = (l + r) // 2

        if total(mid) >= n:
            r = mid
        else:
            l = mid + 1

    k = l
    rem = n
    ans = []
    bag = 1

    for size in range(k, 0, -1):
        count = min(k // size, rem // size)

        for _ in range(count):
            for _ in range(size):
                ans.append(bag)

            bag += 1

        rem -= count * size

    print(k)
    print(*ans)


for _ in range(test_cases()):
    solve()