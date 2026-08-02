"""Given an integer x, return true if x is a , and false otherwise."""
class Solution:
    def isPalindrome(self, x: int) -> bool:
        num = x
        rev = 0
        while (x > 0):
            rev = rev * 10 + (x % 10)
            x//=10
        return rev==num