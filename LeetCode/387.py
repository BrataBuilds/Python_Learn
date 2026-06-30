'''
Given a string s, find the first non-repeating character in it and return its index. If it does not exist, return -1.
'''
class Solution:
    def firstUniqChar(self, s: str) -> int:
        from collections import defaultdict
        d = defaultdict(list)
        for idx, ch in enumerate(s):
            d[ch].append(idx)
        for ch in s:
            if len(d[ch]) == 1:
                return d[ch][0]
        return -1

print(Solution().firstUniqChar("leetcode"))