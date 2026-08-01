"""Given an integer array nums, handle multiple queries of the following type:

    Calculate the sum of the elements of nums between indices left and right inclusive where left <= right.

Implement the NumArray class:

    NumArray(int[] nums) Initializes the object with the integer array nums.
    int sumRange(int left, int right) Returns the sum of the elements of nums between indices left and right inclusive (i.e. nums[left] + nums[left + 1] + ... + nums[right]).

Easier version of 304

"""

class NumArray:

    def __init__(self, nums: list[int]):
        self.prefix_arr = [0] * (len(nums)+1)
        prefix = 0
        for i in range(len(nums)):
            prefix+=nums[i]
            self.prefix_arr[i+1] = prefix
        print(self.prefix_arr)

    def sumRange(self, left: int, right: int) -> int:
        return self.prefix_arr[right+1] - self.prefix_arr[left] 
arr1 = [1, 2, 3, 4, 5, 6, 7]
arr2 = [-2, 0, 3, -5, 2, -1]
na = NumArray(arr2)
print(na.sumRange(0,2))
print(na.sumRange(2,5))
print(na.sumRange(0,5))
