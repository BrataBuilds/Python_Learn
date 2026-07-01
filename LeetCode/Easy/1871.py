'''
You are given a 0-indexed binary string s and two integers minJump and maxJump. 
In the beginning, you are standing at index 0, which is equal to '0'. 
You can move from index i to index j if the following conditions are fulfilled:
'''

class Solution:
        def canReach(self,s: str, minJump: int, maxJump: int):
            i=0
            j=1
            validJumps = []
            while(j<len(s)):
                j+=1
                for k in range(i+minJump, min(i + maxJump, len(s)-1)+1):
                    if (s[k]=="0"):
                        validJumps.append(k)
                if (validJumps):
                    i=max(validJumps)
            if i==len(s)-1 and s[-1]!="1":
                    return True
            else:
                return False
print(Solution().canReach("011010",2,3))