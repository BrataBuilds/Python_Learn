"""Find all the subarrays of an array
There are n(n+1)/ 2 possible subarrays of a given array of size n
Subarray must have only contiguous elements 
therefore for an array [1,2,3], [1,3] cannot be a valid sub array.
"""
def all_subarrays(arr: list[int])->None:
    subarrays = []
    for i in range(len(arr)):
        subarray = []
        for j in range(i,len(arr)):
            subarray = arr[i:j+1]
            if subarray:
                subarrays.append(subarray) 
    print(subarrays)
    print(len(subarrays)==(len(arr)*(len(arr)+1)//2))
all_subarrays([1,2,3,4])