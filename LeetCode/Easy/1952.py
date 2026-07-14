"""Given an integer n, return true if n has exactly three positive divisors. Otherwise, return false."""

class Solution:
    def isPrime(self, n):
        if n==0 or n==1:
            return False
        if n==2:
            return True
        if n%2==0:
            return False
        i=3
        while (i*i <=n):
            if (n%i==0):
                return False
            i+=2
        return True
    def isThree(self, n: int) -> bool:
        if (int(n**0.5)**2)==n and (self.isPrime(int(n**0.5))):
            return True
        else:
            return False