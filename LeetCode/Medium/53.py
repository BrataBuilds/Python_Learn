"""Given an integer array nums, find the with the largest sum, and return its sum."""
class Solution:
    def maxSubArray_c(self, nums: list[int]) -> int:
        # O(n^3) solution
        mx = float('-inf')
        for i in range(len(nums)):
            s = sum(nums[i:])
            if s > 