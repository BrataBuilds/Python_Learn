"""Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.

You may assume that each input would have exactly one solution, and you may not use the same element twice.

You can return the answer in any order."""
class Brute_Force:
    # Brute Force O(n^)
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if (nums[i]+nums[j])==target:
                    return [i,j]
        return []

class Hash_Map:
    """ Using a hashmap, store the  nums values and their indicies in the hash map,
    if the difference between target and current value exists in the hashmap return their indices
    as hashmaps allow lookups in O(1) time, Time complexity is O(n) 
    """
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for i, n in enumerate(nums):
            diff = target - n
            if diff in seen:
                return [seen[diff], i]
            else:
                seen[n] = i
        return []


print(Brute_Force().twoSum([2,7,11,15],9)) 