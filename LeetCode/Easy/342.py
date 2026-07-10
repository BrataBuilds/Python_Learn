"""Given an integer n, return true if it is a power of four. Otherwise, return false.

An integer n is a power of four, if there exists an integer x such that n == 4^^x."""
class Solution:
    def isPowerOfFour(self, n: int) -> bool:
            if n==1 or n==4:
                return True
            elif (n%4==0 and n>0):
                return ((n//4)%4==0) and self.isPowerOfFour(n//4)
            else:
                return False
        
print(Solution().isPowerOfFour(1))