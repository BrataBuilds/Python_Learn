"""
Given a number n, find the digital root of n. 
Digital Root of a number is the recursive sum of its digits until we get a single digit number.
"""
def sum_of_d(n:int):
    s = 0
    while (n > 0):
        s+= n%10
        n //= 10
    return s
def digit_root(n:int):
    while (n>10):
        return sum_of_d(n)

print(digit_root(99999))