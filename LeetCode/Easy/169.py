"""Given an array nums of size n, return the majority element.
The majority element is the element that appears more than ⌊n / 2⌋ times. 
You may assume that the majority element always exists in the array."""
class Solution:
    # Normal soltuion using hashmap
    def majorityElement_1(self, nums: list[int]) -> int:
        from collections import Counter
        c = Counter(nums)
        for i in c.keys():
            if c[i] > len(nums)//2:
                return i
        return 0
    # Followup using linear time and O(1) space
    def majorityElement(self, nums: list[int]) -> int:

print(Solution().majorityElement([2,2,1,1,1,2,2]))