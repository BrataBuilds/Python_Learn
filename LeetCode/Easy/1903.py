"""You are given a string num, representing a large integer. Return the largest-valued odd integer (as a string) that is a non-empty substring of num, or an empty string "" if no odd integer exists.

A substring is a contiguous sequence of characters within a string."""
class Solution:
    def largestOddNumber(self, num: str) -> str:
        n = len(num) - 1
        for i in range(n,-1,-1):
            if int(num[i]) % 2 == 0:
                num = num[:i]
            else:
                break
        return num
                