"""Given an integer n, return true if it is a power of two. Otherwise, return false.

An integer n is a power of two, if there exists an integer x such that n == 2^x."""
class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        if n==1 or n==2:
            return True
        elif (n%2==0 and n>0):
            return ((n//2)%2==0) and self.isPowerOfTwo(n//2)
        else:
            return False
        
print(Solution().isPowerOfTwo(17))
