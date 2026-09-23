"""Bubble sort in python"""
def bubble_sort(arr: list[int]):
    n = len(arr)
    for i in range(n):
        for j in range(n-i-1):
            if arr[j] > arr[j+1]:
                arr[j] , arr[j+1] = arr[j+1] , arr[j]
            print(arr)
arr = [112,4,3,2,1,61,2]
bubble_sort(arr)
print(arr)