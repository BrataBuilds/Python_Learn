"""A number is a perfect number if it is equal to the sum of its proper divisors, 
that is, the sum of its positive divisors excluding the number itself. F
ind whether a given positive integer n is perfect or not. """
def perfect_number(n:int)->bool:
    sum = 0
    for i in range(1,n):
        if (n%i==0):
            sum += i
    return sum==n
print(perfect_number(6))