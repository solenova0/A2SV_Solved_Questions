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
    ans = 0
    count = defaultdict(int)  # count[v] = valid start indices holding value v
    last = {}                 # last index where each value appeared
    s = 0                     # a[s..j] has all distinct values
    removed = 0               # starts below this index are no longer counted

    for j in range(n):
        ans += count[a[j]]
        count[a[j]] += 1

        if last.get(a[j], -1) >= s:
            s = last[a[j]] + 1
        last[a[j]] = j

        lo = max(s - 1, 0)
        while removed < lo:
            count[a[removed]] -= 1
            removed += 1

    print(ans)