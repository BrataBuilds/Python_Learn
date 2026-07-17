"Given two strings s and t, return true if t is an anagram of s, and false otherwise."
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        from collections import Counter
        # return Counter(s)==Counter(t)
        if len(s)!=len(t):
            return False
        s_h = {}
        t_h = {}
        for i in range(len(s)):
            if s[i] not i 
