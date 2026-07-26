"""You are given a positive integer n.
Return the maximum product of any two digits in n.
Note: You may use the same digit twice if it appears more than once in n."""
class Solution:
    def maxProduct(self, n: int) -> int:
        digits = []
        while (n>0):
            digits.append(n%10)
            n//=10
        max_1 = max(digits)
        smax = 0
        for idx, val in enumerate(digits):
            if val==max_1 and idx!=digits.index(max_1):
                return max_1*max_1
            if smax<val<max_1:
                smax = val
        return max_1*smax