"""You are given an array of positive integers nums.

Alice and Bob are playing a game. In the game, 
Alice can choose either all single-digit numbers or all double-digit numbers from nums, 
the rest of the numbers are given to Bob. Alice wins if the sum of her numbers 
is strictly greater than the sum of Bob's numbers.

Return true if Alice can win this game, otherwise, return false."""
class Solution:
    def canAliceWin(self, nums: list[int]) -> bool:
        alice_s = 0
        bob_s = 0
        alice_d = 0
        bob_d = 0
        for i in nums:
            if i<10:
                alice_s +=i
            else:
                bob_d +=i
            if 10<=i<100:
                alice_d+=i
            else:
                bob_s +=i
        return (alice_s > bob_d or alice_d > bob_s)
print(Solution().canAliceWin([1,2,3,4,10]))