""""A permutation of an array of integers is an arrangement of its members into a sequence or linear order.
For example, for arr = [1,2,3], the following are all the permutations of arr: [1,2,3], [1,3,2], [2, 1, 3], [2, 3, 1], [3,1,2], [3,2,1].
The next permutation of an array of integers is the next lexicographically greater permutation of its integer. More formally, if all the permutations of the array are sorted in one container according to their lexicographical order, then the next permutation of that array is the permutation that follows it in the sorted container. 
If such arrangement is not possible, the array must be rearranged as the lowest possible order (i.e., sorted in ascending order).
For example, the next permutation of arr = [1,2,3] is [1,3,2].
Similarly, the next permutation of arr = [2,3,1] is [3,1,2].
While the next permutation of arr = [3,2,1] is [1,2,3] because [3,2,1] does not have a lexicographical larger rearrangement.
Given an array of integers nums, find the next permutation of nums.
The replacement must be in place and use only constant extra memory."""
class Solution:
    """
    1. Traverse the array from the end until you find an element at i where arr[i] < arr[i+1]
    2. Traverse again from the end until you find the first element greater than i
    3. Swap values at i and j.
    4. Reverse the entire array from i+1 and till the end. 
    (This is because from i+1 to the end all elements are in descending order, and in order to get the next lexicographically correct permutation
    they have to be smaller i.e. in ascending order, sorting gives the same result but in nlogn complexity so reverse is better)
    
    """
    
    def nextPermutation(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        i = len(nums) - 2
        while (i>=0 and nums[i] >= nums[i+1]):
            i-=1
        j = len(nums) - 1
        while (j>=0 and nums[j] <= nums[i]):
            j-=1
        if i >=0:
            nums[i], nums[j] = nums[j], nums[i]
        nums[i+1:] = reversed(nums[i+1:])
nums = [3,1,2]
Solution().nextPermutation(nums)
print(nums)