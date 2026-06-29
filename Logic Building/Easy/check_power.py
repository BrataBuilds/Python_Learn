# Given two positive numbers x and y, check if y is a power of x or not.
import math
def check(x,y):
    if x==1 or y==1:
        return True
    else:
        r = math.log(y,x)
        if (int(r)) == r:
            return True
        else:
            return False
        
print(check(2,8))