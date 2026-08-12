"""Given a sorted array of distinct integers and a target value, return the index if the target is found. 
If not, return the index where it would be if it were inserted in order.
You must write an algorithm with O(log n) runtime complexity."""
class Solution:
    # Just binary search
    def searchInsert(self, nums: list[int], target: int) -> int:
        low = 0
        high = len(nums)
        while (low < high):
            mid = low+ (high-low)//2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                low = mid+1
            elif nums[mid] > target:
                high = mid
        return low