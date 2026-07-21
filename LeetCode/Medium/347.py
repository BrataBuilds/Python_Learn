"""Given an integer array nums and an integer k, return the k most frequent elements. 
You may return the answer in any order."""
from collections import Counter
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        res = []
        c = Counter(nums)
        res = list(c.values())
        res.sort()
        return res[:k]