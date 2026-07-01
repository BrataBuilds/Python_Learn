"""Implement a function signFunc(x) that returns:

    1 if x is positive.
    -1 if x is negative.
    0 if x is equal to 0.

You are given an integer array nums. Let product be the product of all values in the array nums.

Return signFunc(product)."""
class Solution:
    def arraySign(self, nums: list[int]) -> int:
        signFunc = lambda x: 1 if (x>0) else -1
        p = 1
        for i in nums:
            p*=i
            if i==0:
                return 0
        return signFunc(p)
print(Solution().arraySign([-1,1,-1,1,-1]))