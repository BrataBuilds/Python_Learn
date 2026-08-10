"""Given an integer array nums, rotate the array to the right by k steps, where k is non-negative."""
class Solution:
    """
    1. Reverse the whole array
    2. Reverse upto k-1 elements
    3. Reverse from kth to last, elements
    """
    
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        k %= len(nums)
        j = len(nums)-1
        i = 0
        while (i<=j):
            nums[i], nums[j] = nums[j], nums[i]
            j-=1
            i+=1
        j = k-1
        i = 0
        while (i<=j):
            nums[i], nums[j] = nums[j], nums[i]
            j-=1
            i+=1
        j = len(nums)-1
        i = k
        while (i<=j):
            nums[i], nums[j] = nums[j], nums[i]
            j-=1
            i+=1
nums = [1,2,3,4,5,6]
Solution().rotate(nums,3)
print(nums)