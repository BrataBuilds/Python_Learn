"""
Given two integer arrays a[] and b[] containing two integers each representing the numerator and denominator of a fraction respectively.
The task is to find the sum of the two fractions and return the numerator and denominator of the result. 
"""

a = [1, 2] 
b = [3, 2]
s = [0, 0]
s[0] = sum(a)
s[1] = sum(b)
print(f"{s[0]}\n-\n{s[1]}")