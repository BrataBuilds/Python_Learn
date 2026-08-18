"""Given two strings s and goal, return true if and only if s can become goal after some number of shifts on s.
A shift on s consists of moving the leftmost character of s to the rightmost position.
For example, if s = "abcde", then it will be "bcdea" after one shift.
"""
class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        # If goal can be formed after a few roations of s, then goal is a substring of s+s
        return len(goal) == len(s) and goal in s+s
    def rotateString_bf(self, s: str, goal: str) -> bool:
        if len(s)!=len(goal):
            return False
        for i in range(len(s)):
            t = s[0]
            s = s[1:] + t
            if s==goal:
                return True
        return False
        
print("abc", "cab+cab")