"""Given an integer array nums, return the greatest common divisor of the smallest number and largest number in nums.

The greatest common divisor of two numbers is the largest positive integer that evenly divides both numbers"""
from math import gcd
class Solution:
    def findGCD(self, nums: list[int]) -> int:
        return gcd(min(nums),max(nums))