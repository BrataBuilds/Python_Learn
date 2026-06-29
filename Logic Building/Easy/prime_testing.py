# Test if a number is prime or not
import math
def is_prime(n):
    if n%2==0 and n!=2:
        return False
    elif n==2:
        return True
    else:
        for i in range(3, int(math.sqrt(n)),2):
            if n%i==0:
                return False
        return True
print(is_prime(19))