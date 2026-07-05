"""Given n, count all 'a' and 'b' that satisfy the 
condition a^3 + b^3 = n. Where (a, b) and (b, a) are considered two different pairs"""
from math import pow
n = 28
# Navie method
count = 0
for a in range(1,n):
    for b in range(1,n):
        if (pow(a,3)+pow(b,3)==n):
            count += 1
print(count)
# O(n^1/3) approach
"""
Traverse a loop until cube root of n 
Subtract i from n
if the difference is a perfect cube increment count 
"""
for i in range(1,int(pow(n,1/3))):
    d =  n - (i**3)
    t = round(d)
    if (t**3==d):
        count+=1
print(count)

