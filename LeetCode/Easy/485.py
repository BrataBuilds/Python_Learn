"""Given a binary array nums, return the maximum number of consecutive 1's in the array.
No extra space was used :)
"""
class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        prevcount = 0
        count = 0
        for i in nums:
            if i==1:
                count += 1
            elif i==0:
                if count > prevcount:
                    prevcount = count
                count = 0
        if count > prevcount:
                    prevcount = count
        return prevcount