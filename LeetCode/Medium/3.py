"""Given a string s, find the length of the longest substring without duplicate characters."""
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        substr = set()
        all_substr = []
        for i in s:
            if i not in substr:
                substr.add(i)
            elif i in substr:
                all_substr.append("".join(substr))
                substr.clear()
                substr.add(i)
        all_substr.append(substr)
        print(all_substr)
        return max(map(len, all_substr))
print(Solution().lengthOfLongestSubstring("au"))