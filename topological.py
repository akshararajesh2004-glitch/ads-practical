from collections import defaultdict, deque

g = defaultdict(list)
n = int(input("No. of edges: "))
for _ in range(n):
    u, v = input("Edge (u v): ").split()
    g[u].append(v)

indeg = defaultdict(int)
for u in g:
    for v in g[u]:
        indeg[v] += 1

q = deque([u for u in g if indeg[u] == 0])
res = []
while q:
    u = q.popleft()
    res.append(u)
    for v in g[u]:
        indeg[v] -= 1
        if indeg[v] == 0:
            q.append(v)

print("Topological Order:", *res)
