"""You are given an array of digits called digits. Your task is to determine the number of distinct three-digit even numbers that can be formed using these digits.
Note: Each copy of a digit can only be used once per number, and there may not be leading zeros."""

class Solution:
    
    def totalNumbers(self, digits: list[int]) -> int:
        from collections import Counter
        counts = Counter(digits)
        result = set()
        for i in range(100,1000,2):
            hund = i//100
            tenths = (i//10)%10
            units = i%10
            num = Counter([hund, tenths, units])
            if (all(num[j] <=counts[j] for j in num)):
                result.add(i)
        return len(result)
    
        
print(Solution().totalNumbers([1,2,3,4]))