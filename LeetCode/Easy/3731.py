"""You are given an integer array nums consisting of unique integers.

Originally, nums contained every integer within a certain range. However, some integers might have gone missing from the array.

The smallest and largest integers of the original range are still present in nums.

Return a sorted list of all the missing integers in this range. If no integers are missing, return an empty list."""
class Solution:
    def findMissingElements(self, nums: list[int]) -> list[int]:
        "O(n) solution"
        mn = min(nums)
        mx = max(nums)
        st = set(nums)
        return [x for x in range(mn, mx+1) if x not in st]
        
    def findMissingElements_bf(self, nums: list[int]) -> list[int]:
        "O(n^2 solution)"
        mi = min(nums)
        ma = max(nums)
        res = []
        for i in range(mi,ma+1):
            if i not in nums:
                res.append(i)
        return res