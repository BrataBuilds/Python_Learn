'''Given a string s, return the lexicographically smallest subsequence 
of s that contains all the distinct characters of s exactly once.

Time Complexity:O(N), where N is the length of s.
Each character is pushed and popped at most once.
Space Complexity: O(1), as the stack, hash map, and set will store at most 26 unique lowercase English letters.
Same as 1081
'''

class Solution:
    def smallestSubsequence(self, s: str) -> str:
        stk = []
        # Store the last index of every unique character as to not delete some character that occurs only once in s
        lastindex = {}
        for idx, val in enumerate(s):
            lastindex[val] = idx
        # Reason why we use an additional seen set is cause the subsequence may not be contiguous with s
        seen = set()
        for idx, val in enumerate(s):
            if val not in seen:
                while stk and idx < lastindex[stk[-1]] and ord(val) < ord(stk[-1]):
                    # Remove illegal char both from seen and stk
                    seen.remove(stk.pop())
            elif val in seen:
                continue
            stk.append(val)
            seen.add(val)
        return "".join(stk)
print(Solution().smallestSubsequence("bcabc"))