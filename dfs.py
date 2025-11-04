g={}
n=int(input("No. of nodes: "))
for _ in range(n):
    v=input("Node: "); g[v]=input("Adj (space sep): ").split()
s=input("Start: ")
vis=set()
def dfs(v):
    if v not in vis:
        print(v,end=" "); vis.add(v)
        for i in g[v]: dfs(i)
print("DFS:",end=" "); dfs(s)
print("\nGraph:",g)
