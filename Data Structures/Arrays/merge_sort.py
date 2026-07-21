"""Merge sort implementation in python"""
class Solution:
    def sortArray(self, nums):
        def mergeSort(arr, left, right):
            if left==right:
                return arr
            mid = (left+right)//2
            mergeSort(arr, left, mid)
            mergeSort(arr, mid+1, right)
            