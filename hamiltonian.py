def is_valid(v, pos, path, graph):
    return graph[path[pos-1]][v] and v not in path

def hamiltonian_util(graph, path):
    if len(path) == len(graph):
        return graph[path[-1]][path[0]]
    for v in range(1, len(graph)):
        if is_valid(v, len(path), path, graph):
            path.append(v)
            if hamiltonian_util(graph, path):
                return True
            path.pop()
    return False

def hamiltonian_cycle(graph):
    path = [0]
    return hamiltonian_util(graph, path)

n = int(input("Enter number of vertices: "))
print("Enter adjacency matrix:")
graph = [list(map(int, input().split())) for _ in range(n)]

if hamiltonian_cycle(graph):
    print("Hamiltonian Cycle exists — NP-Complete problem example.")
else:
    print("No Hamiltonian Cycle exists.")
