"""Given a valid parentheses string s, return the nesting depth of s.
The nesting depth is the maximum number of nested parentheses."""
class Solution:
    def maxDepth(self, s: str) -> int:
        max_depth  = 0
        depth = 0
        for i in s:
            if i == "(":
                depth+=1
            elif i ==")":
                if depth > max_depth:
                    max_depth = depth
                    depth-=1
                else:
                    depth-=1

        return max_depth