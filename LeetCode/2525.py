'''
You are given a positive integer array nums.
The element sum is the sum of all the elements in nums.
The digit sum is the sum of all the digits (not necessarily distinct) that appear in nums.
Return the absolute difference between the element sum and digit sum of nums.
Note that the absolute difference between two integers x and y is defined as |x - y|.
'''
class Solution:
    def __digit_sum(self, n:int)->int:
        sum =0
        while (n>0):
            sum += n % 10
            n //=10
        return sum
    def differenceOfSum(self, nums: list[int]) -> int:
        e_sum = 0
        d_sum = 0
        for i in nums:
            e_sum += i
            d_sum += self.__digit_sum(i)
        return abs(e_sum-d_sum)
    
print(Solution().differenceOfSum([1,15,6,3]))

class Solution2:
    def differenceOfSum(self, nums: list[int]) -> int:
        d_sum = sum(map(int,''.join(map(str, nums))))
        return abs(sum(nums) - d_sum)