"""Given an integer array arr, return true if there are three consecutive odd numbers in the array. Otherwise, return false. """
class Solution:
    def threeConsecutiveOdds(self, arr: list[int]) -> bool:
        o = 0
        for i in arr:
            if (o==3):
                return True
            elif (i%2==0 and o>0):
                o=0
            elif (i%2!=0 and 0<=o<3):
                o+=1
        if (o==3):
            return True
        else:
            return False
print(Solution().threeConsecutiveOdds([1,2,1,1]))