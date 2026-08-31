"""
Given a positive integer n, find the nth Fibonacci number.
"""
n = 10
def fibonacci_bf(n:int)-> int:
    # Brute Force recursion solution, requires O(2^n) time complexity
    if n==0:
        return 0
    elif n  == 1:
        return 1 
    return fibonacci_bf(n-1)+fibonacci_bf(n-2)
    
def fibonacci(n: int)-> int:
    # Iterative approach
    # O(n) solution
    if n == 1:
        return 0
    if n == 2:
        return 1
    res= [0] * n
    res[0] = 0
    res[1] = 1
    for i in range(2, n):
        res[i] = res[i-1] + res[i-2]
    return res[n-1]

for i in range(1,11):
    print(fibonacci(i), end=',')