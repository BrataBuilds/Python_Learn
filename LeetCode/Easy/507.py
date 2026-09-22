"""A perfect number is a positive integer that is equal to the sum of its positive divisors, excluding the number itself. 
A divisor of an integer x is an integer that can divide x evenly.
Given an integer n, return true if n is a perfect number, otherwise return false."""
class Solution:
    def checkPerfectNumber(self, num: int) -> bool:
        if num==1:
            return False
        divisors = [1]
        i = 2
        while (i*i<num):
            if num % i ==0:
                divisors.append(i)
                divisors.append(num // i)
            i+=1
        return sum(divisors)==num
print(Solution().checkPerfectNumber(7))