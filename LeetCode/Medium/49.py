"""Given an array of strings strs, group the anagrams together. You can return the answer in any order."""
from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        """Store the count of each character of each word as the key in a hashmap.
        Append the word to list of values of the same count
        return the values of the hashmap
        """
        res = defaultdict(list[str])
        for s in strs:
            # All lower case characters, so total 26 of them
            count  = [0] * 26
            for c in s:
                # Ord gives the ascii value, we are subtracting to fit the indices of count properly
                # We can also assign the count list to have 112 elements since ord(z) is 112
                count[ord(c)-ord('a')] += 1
            # Store the string in the given count
            # lists cant be used as keys so we use tuples (reason mutability)
            res[tuple(count)].append(s)
        return list(res.values())