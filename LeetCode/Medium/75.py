"""Given an array nums with n objects colored red, white, or blue, sort them in-place so that objects of the same color are adjacent, with the colors in the order red, white, and blue.
We will use the integers 0, 1, and 2 to represent the color red, white, and blue, respectively.
You must solve this problem without using the library's sort function."""

class Solution_1:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # Bubble sort brute force
        isSorted = False
        while (not isSorted):
            isSorted = True
            for i in range(1,len(nums)):
                if nums[i]<nums[i-1]:
                    temp = nums[i]
                    nums[i] = nums[i-1]
                    nums[i-1]=temp
                    isSorted = False
        # Optimal solution 
        """Bucket sort can allow us to sort in O(n) time """
        
class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # Counting sort (self implemented lol)
        arr = [0,0,0]
        for i in nums:
            arr[i] +=1
        nums[:] =  ([0] * arr[0]) + ([1] * arr[1]) + ([2] * arr[2])
nums = [2,0,2,1,1,0]
Solution().sortColors(nums)
print(nums)