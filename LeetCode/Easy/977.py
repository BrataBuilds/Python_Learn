""""Given an integer array nums sorted in non-decreasing order,
return an array of the squares of each number sorted in non-decreasing order."""
class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        sq = lambda x:x**2
        n = list(map(sq,nums))
        n.sort()
        return n
print(Solution().sortedSquares([-4,-1,0,3,10]))