"Given the array of integers nums, you will choose two different indices i and j of that array. Return the maximum value of (nums[i]-1)*(nums[j]-1). "
class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        # Find max and smax
        i = 0
        j = -1
        for k in range(1,len(nums)):
            if nums[k] > nums[i]:
                j = i
                i = k
            elif j==-1 or nums[k] > nums[j]:
                j = k
        return (nums[i]-1)*(nums[j]-1)
print(Solution().maxProduct([10,2,5,2]))