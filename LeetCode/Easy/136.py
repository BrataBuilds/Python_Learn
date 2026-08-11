"""Given a non-empty array of integers nums, every element appears twice except for one. Find that single one.
You must implement a solution with a linear runtime complexity and use only constant extra space."""
class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        res = 0
        """
        XOR: Same elements return 0
        0 ^ N gives N
        [1,2,1,2,4]
        After the entire loop is executed
        result = 0^1^2^1^2^4
        Order doesn't matter, duplicates will cancel each other out
        Only 4 will remain
        """
        
        for i in nums:
            res ^= i
        return res
    
    def singleNumber_bf(self, nums: list[int]) -> int:
        # Brute Force: O(n) time but O(n) space
        seen = set()
        for i in nums:
            if i not in seen:
                seen.add(i)
            else:
                seen.remove(i)
        return seen.pop()