"""Given a string s, sort it in decreasing order based on the frequency of the characters. The frequency of a character is the number of times it appears in the string.

Return the sorted string. If there are multiple answers, return any of them."""
from collections import defaultdict
class Solution:
    def frequencySort(self, s: str) -> str:
        d = defaultdict(int)
        for i in s:
            d[i] += 1
        
        d = sorted(list(d.items()), reverse=True, key= lambda x: x[1])
        res = ""
        for char, val in d:
            res+= char * val
        print(res)
        return res
Solution().frequencySort("1111aabbbc")