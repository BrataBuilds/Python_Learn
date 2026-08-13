"""You are given a 0-indexed integer array nums of even length consisting of an equal number of positive and negative integers.

You should return the array of nums such that the array follows the given conditions:

    Every consecutive pair of integers have opposite signs.
    For all integers with the same sign, the order in which they were present in nums is preserved.
    The rearranged array begins with a positive integer.

Return the modified array after rearranging the elements to satisfy the aforementioned conditions."""
class Solution_bf:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        # Brute Force
        n = len(nums)
        for i in range(n-1):
            # If the two consecutive numbers have the same sign
            if (nums[i]/abs(nums[i])) == (nums[i+1]/abs(nums[i+1])):
                for j in range(i+2, n-2):
                    # Find a number with opposite sign of nums[i]
                    if (nums[j]/abs(nums[j])) != (nums[i]/abs(nums[i])):
                        # Swap it with nums[i+1]
                        nums[i+1], nums[j] = nums[j], nums[i+1]
                        break
        return nums
class Solution_1:
    """O(n) solution but with O(n) space"""
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        positives = []
        negatives = []
        res = []
        n = len(nums)
        for i in nums:
            if i < 0:
                negatives.append(i)
            elif i > 0:
                positives.append(i)
        for i in range(n//2):
            res.append(positives[i])
            res.append(negatives[i])
            
        return res
class Solution:
    """O(n) TC and O(1) SC"""
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        posIndex = 0
        negindex = 1
        res = [0 for i in nums] 
        for i in nums:
            if i < 0:
                res[negindex] = i
                negindex+=2
            else:
                res[posIndex] = i
                posIndex += 2
        return res
print(Solution().rearrangeArray([3,1,-2,-5,2,-4]))
            