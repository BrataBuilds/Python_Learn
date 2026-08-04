"""Implement the myAtoi(string s) function, which converts a string to a 32-bit signed integer.

The algorithm for myAtoi(string s) is as follows:

    Whitespace: Ignore any leading whitespace (" ").
    Signedness: Determine the sign by checking if the next character is '-' or '+', assuming positivity if neither present.
    Conversion: Read the integer by skipping leading zeros until a non-digit character is encountered or the end of the string is reached. If no digits were read, then the result is 0.
    Rounding: If the integer is out of the 32-bit signed integer range [-2^31, 2^31 - 1], then round the integer to remain in the range. Specifically, integers less than -231 should be rounded to -231, and integers greater than 231 - 1 should be rounded to 231 - 1.

Return the integer as the final result."""
from string import digits
class Solution:
    def myAtoi(self, s: str) -> int:
        num = 0
        started = False
        sign  = 1
        s = s.lstrip()
        for i in s:
            if i=='-' and not started:
                sign = -1
                started = True
            elif i=='+' and not started:
                sign = 1
                started = True
            elif i in digits:
                num = num * 10 + int(i)
                started = True
            else:
                break
        if not started:
            return 0
        num *= sign
        if num >= 2**31 -1:
            return 2**31 - 1
        elif num <= -2**31:
            return -(2**31)
        return num
print(Solution().myAtoi("   -001"))

