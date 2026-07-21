"""You are given two integer arrays nums1 and nums2, sorted in non-decreasing order, and two integers m and n, representing the number of elements in nums1 and nums2 respectively.

Merge nums1 and nums2 into a single array sorted in non-decreasing order.

The final sorted array should not be returned by the function, but instead be stored inside the array nums1. To accommodate this, nums1 has a length of m + n, where the first m elements denote the elements that should be merged, and the last n elements are set to 0 and should be ignored. nums2 has a length of n.
"""
class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        f = m-1
        s = n-1
        i = n+m-1
        while (s>=0 and f>=0):
            if  nums1[f] > nums2[s]:
                nums1[i] = nums1[f]
                f-=1
            elif nums2[s] > nums1[f] :
                nums1[i] = nums2[s]
                s-=1
            i-=1
            if i<0:
                break
nums1 = [1,2,3,0,0,0]
nums2 = [2,5,6]
m = 3
n = 3
Solution().merge(nums1,m,nums2,n)
print(nums1)