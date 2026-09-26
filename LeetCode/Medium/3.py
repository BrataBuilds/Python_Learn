"""Given a string s, find the length of the longest substring without duplicate characters."""
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_len = 0
        left = 0
        seen = set()
        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1
            seen.add(s[right])
            max_len = max(max_len, (right - left) + 1)
        return max_len
print(Solution().lengthOfLongestSubstring("abcabcbb"))