"""HCF (Highest Common Factor) of two numbers is the largest number that divides both of them. """
a = 20
b = 28
i = 1
hcf = 1
"""
Normal Approach: Iterate from 1 to min of the given numbers to check
Better Approach: Iterate from min to 1, instead as we have to find GCD we will have fewer comparisons
Best Approach: Euclidean algorithm: Repeatedly subtract the numbers from each until one of them becomes 0. The 
other number is the HCF.
"""
# Normal Approach
def hcf_1(a: int, b:int)->int:
    for i in range(min(a,b),0,-1):
        if (a%i==0 and b%i==0):
            hcf = i
            break
    return hcf
# Best Approach
def hcf(a: int, b:int)-> int:
    while a>0 and b>0:
        if a > b:
            a = a % b
        else:
            b = b % a
    return max(a,b)

print(hcf(25,41))
