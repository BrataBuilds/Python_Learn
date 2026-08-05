"""Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid.

An input string is valid if:
Open brackets must be closed by the same type of brackets.
Open brackets must be closed in the correct order.
Every close bracket has a corresponding open bracket of the same type.
"""
class Solution:
    def isValid(self, s: str) -> bool:
        stk = []
        bks = {'(':')', '{':'}', '[':']'}
        open_bks = bks.keys()
        print(open_bks)
        close_bks = bks.values()
        print(close_bks)
        for i in s:
            if i in open_bks:
                stk.append(i)
            elif i in close_bks and stk:
                if bks[stk[-1]]==i:
                    stk.pop()
                else:
                    return False
            else:
                return False
        return len(stk)==0

print(Solution().isValid("]"))