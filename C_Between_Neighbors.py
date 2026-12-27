class SegTree:
    def __init__(self, a):
        self.n = len(a)
        self.mn = [0] * (4 * self.n)
        self.mx = [0] * (4 * self.n)
        self.build(1, 0, self.n - 1, a)
    def build(self, node, l, r, a):
        if l == r:
            self.mn[node] = self.mx[node] = a[l]
            return

        m = (l + r) // 2
        self.build(2 * node, l, m, a)
        self.build(2 * node + 1, m + 1, r, a)

        self.mn[node] = min(self.mn[2 * node], self.mn[2 * node + 1])
        self.mx[node] = max(self.mx[2 * node], self.mx[2 * node + 1])
    def update(self, node, l, r, p, v):
        if l == r:
            self.mn[node] = self.mx[node] = v
            return

        m = (l + r) // 2

        if p <= m:
            self.update(2 * node, l, m, p, v)
        else:
            self.update(2 * node + 1, m + 1, r, p, v)

        self.mn[node] = min(self.mn[2 * node], self.mn[2 * node + 1])
        self.mx[node] = max(self.mx[2 * node], self.mx[2 * node + 1])
    def firstGE(self, node, l, r, x):
        if self.mx[node] < x:
            return -1

        if l == r:
            return l

        m = (l + r) // 2

        if self.mx[2 * node] >= x:
            return self.firstGE(2 * node, l, m, x)

        return self.firstGE(2 * node + 1, m + 1, r, x)
    def firstLE(self, node, l, r, x):
        if self.mn[node] > x:
            return -1

        if l == r:
            return l

        m = (l + r) // 2

        if self.mn[2 * node] <= x:
            return self.firstLE(2 * node, l, m, x)

        return self.firstLE(2 * node + 1, m + 1, r, x)


t = int(input())
for _ in range(t):
    n, q = map(int, input().split())
    a = list(map(int, input().split()))

    st = SegTree(a)

    for _ in range(q):
        query = list(map(int, input().split()))

        if query[0] == 1:
            p, v = query[1:]
            st.update(1, 0, n - 1, p - 1, v)
        else:
            x = query[1]

            if x < st.mn[1] or x > st.mx[1]:
                print(-1)
                continue

            hi = st.firstGE(1, 0, n - 1, x)

            if hi > 0:
                print(hi)
            else:
                lo = st.firstLE(1, 0, n - 1, x)
                print(1 if lo == 0 else lo)
