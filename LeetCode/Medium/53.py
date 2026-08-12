"""Given an integer array nums, find the with the largest sum, and return its sum."""
class Solution:
    # O(n) solution
    # Kadane's Algorithm
    def maxSubArray(self, nums: list[int]) -> int:
        smax = float('-inf')
        s = 0
        for i in range(len(nums)):
            s += nums[i]
            if s > smax:
                smax = s
            if s < 0:
                s = 0
        print(smax)
        return int(smax)
    
    def maxSubArray_op1(self, nums: list[int]) -> int:
        # O(n^2) solution
        smax = float('-inf')
        n = len(nums)
        for i in range(n):
            s = 0
            for j in range(i, n):
                s+=nums[j]
                if s > smax:
                    smax = s
        return int(smax)    
        print(smax)
    def maxSubArray_bf(self, nums: list[int]) -> int:
        # O(n^3) solution
        smax = float('-inf')
        n = len(nums)
        s = 0
        for i in range(n):
            for j in range(i, n):
                s = sum(nums[i:j+1])
                if s > smax:
                    smax = s
        print(smax)
        return int(smax)
Solution().maxSubArray_bf([-2,1,-3,4,-1,2,1,-5,4])
Solution().maxSubArray_op1([-2,1,-3,4,-1,2,1,-5,4])
Solution().maxSubArray([-2,1,-3,4,-1,2,1,-5,4])

