"""You are given an integer n and an integer start.

Define an array nums where nums[i] = start + 2 * i (0-indexed) and n == nums.length.

Return the bitwise XOR of all elements of nums."""
class Solution:
    def xorOperation(self, n: int, start: int) -> int:
        nums = []
        for i in range(0,n):
            nums.append(start+2*i)
        res = 0
        for i in nums:
            res ^= i
        return res
    
print(Solution().xorOperation(5,0))