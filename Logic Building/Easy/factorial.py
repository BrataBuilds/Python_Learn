"""Given a non-negative integers n, compute the factorial of the given number. 
Factorial of n is defined as n * (n -1) * (n - 2) * ... * 1. For n = 0, the factorial is defined as 1."""
# Recursive method
def factorial(n:int):
    if n < 2:
        return 1
    else:
        return n*factorial(n-1)
print(factorial(5))