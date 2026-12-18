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

# def solve():
#     n = num()
#     a = arr()
#     a.sort()

#     dec = []
#     inc = []
#     for v in a:
#         if not inc or  inc[-1] < v:
#             inc.append(v)
#         elif not dec or dec[-1] < v:
#                 dec.append(v)
#         else:
#              print("NO")
#              return
#     print("YES")
#     print(len(inc))
#     print(*inc)
#     print(len(dec))
#     print(*(dec[::-1]))
def solve():
    n = num()
    a = arr()

    cnt = [0] * 200001

    for v in a:
        cnt[v] += 1

    if max(cnt) > 2:
        print("NO")
        return

    inc = []
    dec = []

    for i in range(200001):
        if cnt[i] == 1:
            inc.append(i)
        elif cnt[i] == 2:
            inc.append(i)
            dec.append(i)

    print("YES")
    print(len(inc))
    print(*inc)

    dec.reverse()

    print(len(dec))
    print(*dec)
for _ in range(test_cases(1)):
    solve()