t = int(input())
for _ in range(t):
    a, b = map(int, input().split())
    if a == b:
        print(-1)
        continue
    best = None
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
            if best is None or c < best:
                best = c
    print(best)