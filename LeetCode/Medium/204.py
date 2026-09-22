"""Given an integer n, return the number of prime numbers that are strictly less than n."""
"""Sieve of Eratosthenes method
Start with an array of all possible primes
Check if arr[i] is true, then i is a prime
mark all multiples of i as false
repeat until you reach end of the array
DP solution
Time Complexity: O(n log(log(n))
Outer loop n times
Second loop sum of n/2, n/3, n/5.... all prime numbers 
Space Complexity: O(n)
"""
class Solution:
    def countPrimes(self, n: int) -> int:
        if n < 2:
            return 0    
        count = 0
        primes = [True] * n
        primes[0] = primes[1] = False
        for i in range(2, int(n**0.5)+1):
            primes[i*i:n:i] = [False] * len(range(i*i, n, i))
        return sum(primes)
print(Solution().countPrimes(0))