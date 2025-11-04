def is_safe(v, c, color, graph):
    for i in range(len(graph)):
        if graph[v][i] and color[i] == c:
            return False
    return True

def solve(v, graph, color, m):
    if v == len(graph): return True
    for c in range(1, m+1):
        if is_safe(v, c, color, graph):
            color[v] = c
            if solve(v+1, graph, color, m): return True
            color[v] = 0
    return False

n = int(input("Enter number of vertices: "))
print("Enter adjacency matrix:")
graph = [list(map(int, input().split())) for _ in range(n)]

color = [0]*n
print("3-Colorable" if solve(0, graph, color, 3) else "Not 3-Colorable (NP-Complete problem)")
