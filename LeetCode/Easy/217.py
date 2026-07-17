"""Given an integer array nums, return true if any value appears at least twice in the array, 
and return false if every element is distinct.


Brute Force: o(n^2) , space O(1) using two nested loops
Sorting: O(nlogn), space O(1) compared each element to the next adjacent 
Hasing: O(n) and space is O(n). store the viewed number in a hash set check if it exits or not

"""
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen = set()
        for i in nums:
            if i not in seen:
                seen.add(i)
            elif i in seen:
                return True
        return False