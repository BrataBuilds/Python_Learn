"""The beauty of a string is the difference in frequencies between the most frequent and least frequent characters.

    For example, the beauty of "abaacc" is 3 - 1 = 2.

Given a string s, return the sum of beauty of all of its substrings."""
from collections import Counter
from functools import reduce

class Solution:
    # Slightly optimised

    def beautySum(self, s: str) -> int:
        n = len(s)
        bsm = 0
        for i in range(n):
            freq = [0 for i in range(26)]
            
        
        return 0

class Solution_bf:
    # O(n^2) solution
    def beauty(self, s: str)-> int:
        c = Counter(s)
        return max(c.values()) - min(c.values())

    def beautySum(self, s: str) -> int:
        substr = []
        for i in range(len(s)):
            for j in range(i,len(s)):
                substr.append(s[i:j+1])
        sm = 0
        for i in substr:
            sm += self.beauty(i)
        return sm