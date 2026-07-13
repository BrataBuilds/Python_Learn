"""Given a number n. Find its unique prime factors in increasing order."""
from math import sqrt
def prime_factor(n: int)->list[int] :
    primes = [1]
    temp = n
    if n % 2 ==0:
        primes.append(2)
    i = 3
    while(i*i <=n):
        if n%i==0:
            primes.append(i)
            while (n % i==0):
                n //= i
        i+=2
    primes.append(temp)
    return primes
print(prime_factor(21412412))