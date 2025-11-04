from collections import deque

n = int(input("Enter number of vertices: "))
graph = {i: [] for i in range(n)}

for i in range(n):
    edges = list(map(int, input(f"Enter neighbors of vertex {i}: ").split()))
    graph[i] = edges

start = int(input("Enter starting vertex: "))
visited, q = set(), deque([start])

print("BFS Traversal:", end=" ")
while q:
    v = q.popleft()
    if v not in visited:
        print(v, end=" ")
        visited.add(v)
        q.extend([x for x in graph[v] if x not in visited])
