"""Rotation of Array
Rotating an array means moving its elements in a circle by a set number of steps.
This happens in place so no need to return anything.
Left: First item(s) shift to the back
Example: 
Input:
nums = [1,2,3,4,5]  
Output:
1. [2,3,4,5,1]
2. [3,4,5,1,2]

Right: Last items move to the front
1. [5,1,2,3,4]
2. [4,5,1,2,3]
. """
class ArrayRotate:
    def left_rotate(self, arr:list[int], k:int = 1)-> None:
        # O(N) time complexity, O(1) space complexity
        # for i in range(k):
        #     a = arr.pop(0)
        #     arr.append(a)
        if not arr:
            return 
        k = k % len(arr)
        arr[:] = arr[k:] + arr[:k] 
        
    def right_rotate(self, nums:list[int], k:int = 1)-> None:
        # O(N) time complexity, O(1) space complexity
        """Three step reverse, reverse the array
        Reverse the first k elements
        Reverse the remaining elements
        """
        k %= len(nums)
        j = len(nums)-1
        i = 0
        while (i<=j):
            nums[i], nums[j] = nums[j], nums[i]
            j-=1
            i+=1
        j = k-1
        i = 0
        while (i<=j):
            nums[i], nums[j] = nums[j], nums[i]
            j-=1
            i+=1
        j = len(nums)-1
        i = k
        while (i<=j):
            nums[i], nums[j] = nums[j], nums[i]
            j-=1
            i+=1
            
nums = [1,2,3,4,5]
nums2 = [1,2,3,4,5]
k = 3
ArrayRotate().left_rotate(nums, k)
ArrayRotate().right_rotate(nums2, k)
print(f"Left Rotate: {nums}")
print(f"Right Rotate: {nums2}")