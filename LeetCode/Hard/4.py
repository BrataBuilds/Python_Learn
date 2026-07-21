"""
Given two sorted arrays nums1 and nums2 of size m and n respectively, return the median of the two sorted arrays.
The overall run time complexity should be O(log (m+n)).
"""
class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]):
        res = []
        i = 0
        j = 0
        while (i<len(nums1) and j<len(nums2)):
            if nums1[i]<=nums2[j]:
                res.append(nums1[i])
                i+=1
            elif nums1[i]>=nums2[j]:
                res.append(nums2[j])
                j+=1
        while (i<len(nums1)):
            res.append(nums1[i])
            i+=1
        while (j<len(nums2)):
            res.append(nums2[j])
            j+=1
        print(res)
        if len(res)%2==0:
            return float((res[len(res)//2-1]+res[len(res)//2])/2)
        else:
            return float(res[len(res)//2])
        

        # while (start < end):
print(Solution().findMedianSortedArrays([1,3],[2]))