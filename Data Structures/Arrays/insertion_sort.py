"""
Insertion sort implementation in python.
Time Complexity : O(n^2) when unsorted and O(n) when sorted
1. Initialise the first element in a temp variable 
2. Start a loop from 2nd element to the end of the array
3. Compare the 2nd element with the first, if it is smaller swap their places.
4. Compare the 3rd element with 1st and 2nd, swap if smaller
5. Repeat for the entire array

Outer loop moves forward
Inner loop moves backward

Generally fewer comparisons than bubble sort

"""
def insertionSort(arr: list[int])->list[int]:
    for i in range(1, len(arr)):
        print(arr)
        temp = arr[i]
        j = i - 1
        """Move to the back of the array, until j hits 0 or 
        element at j is smaller than temp"""
        while (j>=0 and arr[j]>temp):
            # Shift current element to the right
            arr[j+1] = arr[j]
            j -= 1
        # Place the temp at its correct spot
        arr[j+1] = temp
    return arr
        
print(insertionSort([4,3,2,1,61,2]))