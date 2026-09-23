"""Given a string s, find the length of the longest substring without duplicate characters."""
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        seen = set()
        max_len = 0
        for right, char in enumerate(s):
            if char not in seen:
                seen.add(char)
            else:
                seen.remove(char)
print(Solution().lengthOfLongestSubstring("pwwkew"))