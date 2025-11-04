# Floyd Warshall Algorithm
n = int(input("Enter number of vertices: "))
dist = []

print("Enter adjacency matrix (use 999 for infinity):")
for i in range(n):
    dist.append(list(map(int, input().split())))

for k in range(n):
    for i in range(n):
        for j in range(n):
            if dist[i][k] + dist[k][j] < dist[i][j]:
                dist[i][j] = dist[i][k] + dist[k][j]

print("\nShortest distance matrix:")
for i in range(n):
    print(*dist[i])
   