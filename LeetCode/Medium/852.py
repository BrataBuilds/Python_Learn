"""You are given an integer mountain array arr of length n where 
the values increase to a peak element and then decrease.
Return the index of the peak element.
Your task is to solve it in O(log(n)) time complexity."""
class Solution:
    def peakIndexInMountainArray(self, arr: list[int]) -> int:
        low  = 0
        high = len(arr) -1
        while (low<high):
            mid = (low+high)//2
            if arr[mid] < arr[mid+1]:
                low = mid+1
            elif arr[mid] > arr[mid+1]:
                high = mid
        return low
print(Solution().peakIndexInMountainArray([0,2,1,0]))