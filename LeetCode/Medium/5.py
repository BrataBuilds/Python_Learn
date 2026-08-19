"""Longest Palindromic Substring"""
class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = ""
        reslen = 0
        n =  len(s)
        for i in range(n):
            left = i
            right = i
            while (left >=0 and right <n) and (s[left]==s[right]):
                if (right - left +1) > reslen:
                    res = s[left:right+1]
                    reslen = right - left + 1
                left -=1
                right += 1
            left = i
            right = i+1
            while (left >=0 and right <n) and (s[left]==s[right]):
                if (right - left +1) > reslen:
                    res = s[left:right+1]
                    reslen = right - left + 1
                left -=1
                right += 1
        return res