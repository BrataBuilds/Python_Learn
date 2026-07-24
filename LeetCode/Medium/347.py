"""Given an integer array nums and an integer k, return the k most frequent elements. 
You may return the answer in any order."""
from collections import Counter

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freqs = [[] for i in range(len(nums) + 1)]
        counts = Counter(nums).most_common()
        for num, count in counts.items():
            freqs[count].append(num)
        print(freqs)
        res = []
        for i in range(len(freqs)-1,-1,-1):
            for n in freqs[i]:
                if len(res)==k:
                    return res
                res.append(n)
        return res
    
    # Brute force
    def topKFrequent_1(self, nums: list[int], k: int) -> list[int]:
        counts = Counter(nums)
        counts = list(counts.items())
        c = lambda c:c[1]
        count = sorted(counts,key=c,reverse=True)
        res = [count[i][0] for i in range(k)]
        return res
    
    # Lowest space complexity
    def topKFrequent_2(self, nums: list[int], k: int) -> list[int]:
        return [i[0] for i in Counter(nums).most_common(k)]
    
    
print(Solution().topKFrequent_2([3,1,2,4,3,2,1,1],1))