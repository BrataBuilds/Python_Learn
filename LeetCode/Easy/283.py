"""Given an integer array nums, move all 0's 
to the end of it while maintaining the relative order of the non-zero elements.
Note that you must do this in-place without making a copy of the array."""
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        Traverse the array to find a non zero number
        If found, swap it with the first element 
        Increment our index tracker
        Repeat for all the elements in the array
        """
        non_zero = 0
        for i in range(len(nums)):
            if nums[i] != 0:
                nums[i], nums[non_zero] = nums[non_zero], nums[i]
                non_zero += 1
        print(nums)
Solution().moveZeroes([0,1,0,2,3,0,5,0])
