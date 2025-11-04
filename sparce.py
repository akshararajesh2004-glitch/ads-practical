n = int(input("Enter number of vertices: "))
print("Enter adjacency matrix:")
g = [list(map(int, input().split())) for _ in range(n)]

edges = sum(sum(row) for row in g) // 2
print("Edges:", edges)
if edges < n*(n-1)//4:
    print("Graph is Sparse — many NP-Complete problems arise on such graphs.")
else:
    print("Graph is Dense.")
