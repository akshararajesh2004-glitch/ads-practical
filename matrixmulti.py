def matrix_chain_order(p):
    n = len(p) - 1
    m = [[0 for _ in range(n)] for _ in range(n)]

    for L in range(2, n + 1):  
        for i in range(n - L + 1):
            j = i + L - 1
            m[i][j] = float('inf')
            for k in range(i, j):
                q = m[i][k] + m[k + 1][j] + p[i] * p[k + 1] * p[j + 1]
                if q < m[i][j]:
                    m[i][j] = q
    return m[0][n - 1]

n = int(input("Enter number of matrices: "))
p = []

print("Enter dimensions:")
for i in range(n + 1):
    val = int(input(f"Dimension {i + 1}: "))
    p.append(val)

print("Matrix dimensions:", p)
print("Minimum number of multiplications is:", matrix_chain_order(p))
