"""Given an unsorted array of integers nums, return the length of the longest consecutive elements sequence.
You must write an algorithm that runs in O(n) time.
"""
class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        # O(n^2) solution will give TLE Error
        
        # O(1) lookups
        lookup = set(nums)
        # Some edge cases with some empty arrays
        if not lookup:
            return 0
        max_count = 1
        for i in lookup:
            count = 1
            # Only start counting if current number is the first one /smallest one in the order
            if i-1 not in lookup:
                while (i+1 in lookup):
                    count+=1
                    i+=1
            max_count = max(max_count, count)
        print(max_count)
        return max_count
Solution().longestConsecutive([100,4,200,2,1,3])