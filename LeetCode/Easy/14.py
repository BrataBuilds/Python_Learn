"""Write a function to find the longest common prefix string amongst an array of strings.

If there is no common prefix, return an empty string ""."""
class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        # Brute force O(n*m) where n is the min no of characters and m is the number of words
        seen = ""
        for i in range(len(strs[0])):
            if all(s.startswith(strs[0][0:i+1]) for s in strs):
                seen+=(strs[0][i])
            else:
                return seen
        return seen
print(Solution().longestCommonPrefix(["a"]))