"""The frequency of an element is the number of times it occurs in an array.
You are given an integer array nums and an integer k. In one operation, you can choose an index of 
nums and increment the element at that index by 1.
Return the maximum possible frequency of an element after performing at most k operations.
"""
class Solution:
    def maxFrequency(self, nums: list[int], k: int) -> int:
        nums.sort(reverse=True)
        count = 1
        m = nums[0]
        for i in range(len(nums)-1,0,-1):
            if 0 < m - nums[i] <= k:
                count += 1
                k = k - (m-nums[i])
        print(nums)
        return count
print(Solution().maxFrequency([1,2,4],5))