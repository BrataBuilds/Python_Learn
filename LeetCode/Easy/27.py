"""Given an integer array nums and an integer val, remove all occurrences of val in nums in-place. 
The order of the elements may be changed. Then return the number of elements in nums which are not equal to val.

Consider the number of elements in nums which are not equal to val be k, to get accepted, you need to do the following things:

Change the array nums such that the first k elements of nums contain the elements which are not equal to val. The remaining elements of nums are not important as well as the size of nums.
Return k.
"""
class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        count = 0
        i=0
        end = len(nums)
        while i<end:
            if nums[i]==val:
                end-=1
                for j in range(i,end):
                    temp = nums[j]
                    nums[j] = nums[j+1]
                    nums[j+1] = temp
            else:
                count+=1
                i+=1
            
        print(nums)
        return count
print(Solution().removeElement([0],2))
