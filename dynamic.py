def fib_topdown(n, memo={}):
    if n <= 1:
        return n
    if n not in memo:
        memo[n] = fib_topdown(n-1, memo) + fib_topdown(n-2, memo)
    return memo[n]

def fib_bottomup(n):
    if n <= 1:
        return n
    dp = [0, 1]
    for i in range(2, n+1):
        dp.append(dp[i-1] + dp[i-2])
    return dp[n]

n = int(input("Enter n: "))
print("Top-Down result:", fib_topdown(n))
print("Bottom-Up result:", fib_bottomup(n))
