"""Given an integer array nums, find three numbers whose product is maximum and return the maximum product."""
from typing import List
import sys
class Solution:
    def maximumProduct_1(self, nums: List[int]) -> int:
        # nlogn
        nums.sort()
        return max((nums[-1]*nums[-2]*nums[-3]),nums[0]*nums[1]*nums[-1])

    def maximumProduct(self, nums: List[int]) -> int:
        # O(n)
        max_1 = max_2 = max_3 = float('-inf')
        min_1 = min_2 = float('inf')
        for i in nums:
            if i>max_1:
                max_3 = max_2
                max_2 = max_1
                max_1 = i
            elif i>max_2:
                max_3 =  max_2
                max_2 = i
            elif i>max_3:
                max_3 = i
            if i<min_1:
                min_2 = min_1
                min_1 = i
            elif i<min_2:
                min_2=i
        return max(int(max_1*max_2*max_3),int(min_1*min_2*max_1))
print(Solution().maximumProduct([-4,-2,1,2,3,4]))