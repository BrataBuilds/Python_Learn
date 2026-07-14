"""You are given an integer array queries[], where each element represents a query value n. 
For every n in the array, determine how many numbers less than or equal to n have exactly 3 divisors."""
from math import sqrt
def threeDivisors(queries: list[int])-> list[int]:
    # A number with only 3 diviors is perfect square
    total= []
    for i in queries:
        count = 0
        for j in range(2,i+1):
            if int(sqrt(j)**2)==j:
                count+=1
        total.append(count)
    return total
def isPrime( n):
        if n==0 or n==1:
            return False
        if n==2:
            return True
        if n%2==0:
            return False
        i=3
        while (i*i <n):
            if (n%i==0):
                return False
            i+=2
        return True
if __name__ == "__main__":
    queries = [6, 10, 100]
    
    ans = threeDivisors(queries)
    print(isPrime(100**0.5))
    print(ans)