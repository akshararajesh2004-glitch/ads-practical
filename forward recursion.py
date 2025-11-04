def forward_sum(n, accum=0):
    if n == 0:
        return accum  
    else:
        return forward_sum(n - 1, accum + n)  

n=int(input("enter value of n:"))
result = forward_sum(n)
print("Sum of first", n," natural numbers using forward recursion:", result)
