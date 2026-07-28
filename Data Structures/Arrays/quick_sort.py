"""Quick sort implementation in Python
It is a part of a divide and conquer algorithm with an average time complexity of O(nlogn) however it is not stable and can give 
a complexity of O(n^2) instead when the array is already sorted or if one of the sub arrays contains no elements
1. Begin by chosing a pviot element, it can be anything from either being the first element, last element or the middle element 
We will have two implementations :
a. Selecting the last element (Lomuto Partition)
b. Selecting a random element (Reduces the probability of bad pivot)
2. Partition the array such that all the elements to the left of the pivot are smaller, and on the right of the pivot are larger
3. Recursively call the function for the left half and the right half of the array
4. Base case: If the array has only 1 element, then return the arr 

"""
# a. Using lomuto partition
def swap(arr, i, j):
    temp = arr[i]
    arr[i] = arr[j]
    arr[j] = temp
class Loumuto_Partiton:
    """Select the last element of the array, 
    if an element is smaller than pivot, move it to the left,
    at the end place the pivot into its correct position"""
    def partition(self, arr, low, high):
        # Pick the last element
        pivot = arr[high]
        # Move our pointer to the left of low as to check arr[low] as well
        i = low - 1
        for j in range(low, high):
            # Move all elements smaller than pivot to the left
            if arr[j] <= pivot:
                i+=1
                swap(arr, i, j)
        # Move pivot to its correct place, i.e. just after all the "left and smaller" elements
        swap(arr, i+1, high)
        # Return the position of the pivot
        return i + 1
    
    def quick_sort(self, arr: list[int], low:int, high:int):
        # Base Case 
        if low < high:
            pivot = self.partition(arr, low, high)
            # Recursively call the function on the left half and the right half of the pivot
            self.quick_sort(arr, low, pivot-1)
            self.quick_sort(arr, pivot+1, high)
class RandomPartition:
    def partition(self, arr, low, high):
        pass
    def quick_sort(self, arr: list[int], low:int, high:int):
        pass

        
        
        
if __name__=="__main__":
    arr = [9,10,6,8,1,5,2,3,8]
    n = len(arr)
    Loumuto_Partiton().quick_sort(arr, 0, n-1)
    isSorted = False
    for i in range(0, len(arr)-1):
        isSorted = False
        if arr[i] <= arr[i+1]:
            isSorted = True
        else:
            break
    print(arr)
    print(isSorted)