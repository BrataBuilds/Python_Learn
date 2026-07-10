"""Given an integer n, return true if it is a power of three. Otherwise, return false.

An integer n is a power of three, if there exists an integer x such that n == 3^x."""
class Solution:
    def isPowerOfThree(self, n: int) -> bool:
            if n==1 or n==3:
                return True
            elif (n%3==0 and n>0):
                return ((n//3)%3==0) and self.isPowerOfThree(n//3)
            else:
                return False
        
print(Solution().isPowerOfThree(27))