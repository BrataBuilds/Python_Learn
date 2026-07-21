"""Given a fixed-length integer array arr, duplicate each occurrence of zero, shifting the remaining elements to the right.
Note that elements beyond the length of the original array are not written. 
Do the above modifications to the input array in place and do not return anything."""
class Solution:
    def duplicateZeros(self, arr: list[int]) -> None:
        """
        Do not return anything, modify arr in-place instead.
        Brute force using shifting to the right of the array
        """
        i=0
        while i < len(arr):
            if arr[i]==0 and i!=len(arr)-1:
                for j in range(len(arr)-1,i,-1):
                    arr[j] = arr[j-1]
                arr[i+1] = 0
                i+=1
            i+=1
        