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
    count = {}      
    last = {}       
    s = 0           
    l = 0          
    removed = 0     

    for j in range(n):
        ans += count.get(a[j], 0)
        count[a[j]] = count.get(a[j], 0) + 1

        if a[j] in last and last[a[j]] >= s:
            s = last[a[j]] + 1
        last[a[j]] = j

        l = max(s - 1, 0)
        while removed < l:
            count[a[removed]] -= 1
            removed += 1

    # for i in range(n):
    #     seen = set()
    #     for j in range(i + 1, n):
    #         if a[j] == a[i]:
    #             ans += 1
    #         if a[j] in seen:
    #             break
    #         seen.add(a[j])
    print(ans)

for _ in range(test_cases()):
    solve()