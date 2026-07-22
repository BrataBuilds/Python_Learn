"""This problem is an interactive problem.)
You may recall that an array arr is a mountain array if and only if:
    arr.length >= 3
    There exists some i with 0 < i < arr.length - 1 such that:
        arr[0] < arr[1] < ... < arr[i - 1] < arr[i]
        arr[i] > arr[i + 1] > ... > arr[arr.length - 1]
Given a mountain array mountainArr, return the minimum index such that mountainArr.get(index) == target. 
If such an index does not exist, return -1.
You cannot access the mountain array directly. You may only access the array using a MountainArray interface:
    MountainArray.get(k) returns the element of the array at index k (0-indexed).
    MountainArray.length() returns the length of the array.
Submissions making more than 100 calls to MountainArray.get will be judged Wrong Answer. 
Also, any solutions that attempt to circumvent the judge will result in disqualification."""
# """
# This is MountainArray's API interface.
# You should not implement it, or speculate about its implementation
# """
#class MountainArray:
#    def get(self, index: int) -> int:
#    def length(self) -> int:
class MountainArray:
    def get(self, index):
        return 1
    def length(self):
        return 1

class Solution:
    def findInMountainArray(self, target: int, mountainArr: MountainArray) -> int:
        if mountainArr.length() < 3:
            return -1
        low = 0
        high = mountainArr.length()-1
        while (low<high):
            mid  = (high+low)//2
            if mountainArr.get(mid) < mountainArr.get(mid+1):
                low = mid + 1
            else:
                high = mid
        peak = low
        def binarySearch(low, high, mountainArr):
            while (low<=high):
                mid = (high+low)//2
                if mountainArr.get(mid)==target:
                    return mid
                elif mountainArr.get(mid) < target:
                    low = mid + 1
                else:
                    high = mid - 1
            else:
                return -1
        def revBinary(low, high, mountainArr):
            while (low<=high):
                mid = (high+low)//2
                if mountainArr.get(mid)==target:
                    return mid
                elif mountainArr.get(mid) > target:
                    low = mid + 1
                else:
                    high = mid - 1
            else:
                return -1

        left_half = binarySearch(0, peak, mountainArr)
        right_half = revBinary(peak+1, mountainArr.length()-1,mountainArr)
        if left_half == right_half == -1:
            return -1
        elif left_half == -1:
            return right_half
        elif right_half == -1:
            return left_half
        else:
            return min(left_half, right_half)

