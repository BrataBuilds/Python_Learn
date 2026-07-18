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
        res = nums[0]
        count = 0
        for i in range(1,len(nums)):
            if res==nums[i]:
                count+=1
            elif res!=nums[i] and count ==0:
                res = nums[i]
            elif res!=nums[i]:
                count -= 1
        return res

print(Solution().majorityElement([2,2,1,1,1,2,2]))