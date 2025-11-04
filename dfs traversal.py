def dfs(v, visited, graph):
    visited.add(v)
    print(v, end=" ")
    for u in graph[v]:
        if u not in visited:
            dfs(u, visited, graph)

n = int(input("Enter number of vertices: "))
graph = {i: [] for i in range(n)}

for i in range(n):
    graph[i] = list(map(int, input(f"Enter neighbors of vertex {i}: ").split()))

start = int(input("Enter starting vertex: "))
print("DFS Traversal:", end=" ")
dfs(start, set(), graph)
