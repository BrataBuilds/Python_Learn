"""You are given an integer array nums of length n and an integer array queries.
Let gcdPairs denote an array obtained by calculating the of all possible pairs (nums[i], nums[j]), where 0 <= i < j < n, and then sorting these values in ascending order.
For each query queries[i], you need to find the element at index queries[i] in gcdPairs.
Return an integer array answer, where answer[i] is the value at gcdPairs[queries[i]] for each query.
The term gcd(a, b) denotes the greatest common divisor of a and b."""
class Solution:
    def gcdValues(self, nums: list[int], queries: list[int]) -> list[int]:
        from math import gcd
        gcdPairs = []
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                gcdPairs.append(gcd(nums[i],nums[j]))
        gcdPairs.sort()
        res = []
        for i in queries:
            res.append(gcdPairs[i])
        return res
        
print(Solution().gcdValues([2,3,4],[0,2,2]))