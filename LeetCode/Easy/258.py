"""Given an integer num, repeatedly add all its digits until the result has only one digit, and return it."""
class Solution_bf:
    def addDigits(self, num: int) -> int:
        if num == 0:
            return 0
        result = 0
        while(num > 0):
            result += num % 10
            num = num // 10
        if (result >= 10):
            return self.addDigits(result)
        else:
            return result
class Solution:
    # O(1) solution
    def addDigits(self, num: int) -> int:
        return num % 9 if num % 9!=0 else 9 if num > 0 else 0

    
        
    