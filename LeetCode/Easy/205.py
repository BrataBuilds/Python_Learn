"""Given two strings s and t, determine if they are isomorphic.

Two strings s and t are isomorphic if the characters in s can be replaced to get t.

All occurrences of a character must be replaced with another character while preserving the order of characters. 
No two characters may map to the same character, but a character may map to itself."""
class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        # One-one mapping so we need two dicts to backtrack and check
        m1 = dict()
        m2 = dict()
        for char_s, char_t in zip(s,t):
            # Check if char_s already exists in m1 and is mapped to another character in t
            if char_s in m1 and m1[char_s] != char_t:
                return False
            # Same here Check if char_t already exists in m2 and is mapped by another character from s
            if char_t in m2 and m2[char_t] != char_s:
                return False
            m1[char_s] = char_t
            m2[char_t] = char_s
        return True