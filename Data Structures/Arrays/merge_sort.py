"""Merge sort implementation in python
Merge Sort :
An algorithm that reliably gives worst case O(nlogn) time complexity
Based on the divide and conquer algorithm.
1. Divide the array into subarrays until only one element is left
2. Merge the subarrays such that the smaller values appear on the left and larger values on the right
3. Repeat until the whole array is re-assembled
Also requires recursion
Stable sort: Preserves the relative order of identical elements 
Requires additional O(n) space for temporary arrays.
More time is spent on conquer step
Less time is spent on divide step
"""
class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:
        
        def merge(arr, L, M, R):
            left = arr[L:M+1]
            right = arr[M+1:R+1]
            i, j, k = L,0,0
            while (j<len(left) and k<len(right)):
                if left[j]<=right[k]:
                    arr[i] = left[j]
                    j+=1
                else:
                    arr[i] = right[k]
                    k+=1
                i+=1
            while (j<len(left)):
                arr[i] = left[j]
                i+=1
                j+=1
            while (k<len(right)):
                arr[i] = right[k]
                k+=1
                i+=1
            
        
        def mergeSort(arr, l, r):
            if l==r:
                return arr
            mid = (l+r)//2
            mergeSort(arr, l, mid)
            mergeSort(arr, mid+1, r)
            merge(arr, l, mid, r)
            return arr

        return mergeSort(nums, 0, len(nums)-1)
    
print(Solution().sortArray([3,1,4,2]))