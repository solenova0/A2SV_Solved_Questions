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
    n, k = mapinput()
    word = input().strip()
    
    suffix = [0] * (n + 1)
    
    for i in range(n - 1, -1, -1):
        suffix[i] = suffix[i + 1] + (word[i] == 'l')
    
    res = 0
    cnt = 0
    
    for i in range(n - 1):
        if i > 0:
            cnt += (word[i - 1] == 'o')
    
        costw = 0 if word[i] == 'w' else 1
        costl = 0 if suffix[i + 1] > 0 else 1
        rem = k - costw - costl
    
        if rem < 0:
            continue
        v = cnt + min(i - cnt, rem)
    
        if v > 0:
            res = max(res, v + 2)
    
    print(res)
    

for _ in range(test_cases()):
    solve()