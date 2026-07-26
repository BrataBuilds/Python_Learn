"""Given a signed 32-bit integer x, return x with its digits reversed. If reversing x causes the value to go outside the signed 32-bit integer range [-231, 231 - 1], then return 0.

Assume the environment does not allow you to store 64-bit integers (signed or unsigned)."""
class Solution:
    def reverse(self, x: int) -> int:
        upper_limit = list(map(int, str(2**31-1)))
        lower_limit = -2**31
        isneg = False
        if x < 0:
            x = abs(x)
            isneg=True
        
        rev = 0
        if x < 1_000_000_000:
            while (x > 0):
                rev = rev * 10 + (x % 10)
                x//=10
        else:
            rev_l = []
            i = 0
            while (x>0):
                rev_l.append(x%10)
                x//=10
            for i in range(len(rev_l)):
                if rev_l[i] < upper_limit[i]:
                    break
                if rev_l[i] > upper_limit[i]:
                    return 0
            for i in rev_l:
                rev =  rev * 10 + i
        if isneg:
            rev = -rev
        return rev
print(Solution().reverse(-2147483412))