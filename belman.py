n, m = map(int, input("Enter vertices and edges: ").split())
edges = [tuple(map(int, input("u v w: ").split())) for _ in range(m)]
src = int(input("Enter source: "))
dist = [float('inf')]*n
dist[src] = 0
for _ in range(n-1):
    for u, v, w in edges:
        if dist[u] + w < dist[v]:
            dist[v] = dist[u] + w
print("Distances:", dist)
