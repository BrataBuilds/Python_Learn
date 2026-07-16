"""Given a number in the form of string s, Check if the number is divisible by 11 or not. 
The input number may be large and it may not be possible to store it even if we use long long int.
Rule: Check alternative digits first find their different then find their sum, repeat for all until you recieve 0
"""

def divisibility_11(num: str)-> bool:
    n = int(num)
    sum = 0
    i=0
    while(n>0):
        if i%2==0:
            sum-=n%10
        else:
            sum+=n%10
        n //=10
        i+=1
    if sum==0:
        return True
    else:
        return False
print(divisibility_11("121"))
