n, m = map(int, input().split())
edges = []
adj = [[] for _ in range(n)]

for i in range(m):
    u, v = map(int, input().split())
    u -= 1
    v -= 1

    edges.append((u, v))
    adj[u].append(v)
    adj[v].append(u)

color = [-1] * n
color[0] = 0

q = [0]
front = 0

while front < len(q):
    u = q[front]
    front += 1

    for v in adj[u]:
        if color[v] == -1:
            color[v] = 1 - color[u]
            q.append(v)

        elif color[v] == color[u]:
            print("NO")
            exit()

ans = []

for u, v in edges:
    if color[u] == 0:
        ans.append('0')
    else:
        ans.append('1')

print("YES")
print(''.join(ans))
