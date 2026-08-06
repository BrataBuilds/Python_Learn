"""Given an integer array nums, return an array answer such that answer[i] is equal to the product 
of all the elements of nums except nums[i].
The product of any prefix or suffix of nums is guaranteed to fit in a 32-bit integer.
You must write an algorithm that runs in O(n) time and without using the division operation."""
class Solution_1:
    
    """Calculate the prefix and the postfix arrays of the given array.
    To make the final array, multiply the prefix value at (i-1) with post fix value at 
    (i+1). This ensures we do not include the ith element and no division operation is 
    required
    """
    
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        # Create the prefix array
        prefix = 1
        prefix_prod = [1] * len(nums)
        for i in range(len(nums)):
            prefix *= nums[i]
            prefix_prod[i] = prefix
        # Create the postfix array
        postfix_prod = [1] * len(nums)
        postfix = 1
        for i in range(len(nums)-1,-1,-1):
            postfix *= nums[i]
            postfix_prod[i] = postfix
        res = [0] * len(nums)
        for i in range(0,len(nums)):
            if i == 0:
                res[0] = postfix_prod[i+1]
            elif i == len(nums) - 1:
                res[-1] = prefix_prod[i-1]
            else:
                res[i] = prefix_prod[i-1]*postfix_prod[i+1]
        return res
        
# Proper Solution
class Solution:
#    Using only one array to calculate the prefix and postfix
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        res = []
        prefix = 1
        for i in nums:
            res.append(prefix) 
            prefix *= i
        # Now becomes postfix
        print(res)
        postfix = 1
        for i in range(len(nums)-1,-1,-1):
            res[i] *= postfix
            postfix *= nums[i]
        return res
print(Solution().productExceptSelf([4,3,2,1,2]))