"""Selection Sort in python
Time Complexity: O(n^2) always
Finds the min element of the array then swaps with the first element.
Continue this process until the whole array is sorted
It is said to be unstable as it doesn't keep equal items in their original order
"""
def SelectionSort(arr: list[int])->list[int]:
    for i in range(len(arr)):
        min_index = i
        for j in range(i+1,len(arr)):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr
print(SelectionSort([3,2,1,4,51,2]))