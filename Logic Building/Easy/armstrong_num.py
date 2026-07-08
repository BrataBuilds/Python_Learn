"""Given a number x, determine whether the given number is Armstrong's number or not. 
A positive integer of n digits is called an Armstrong number of order n (order is the number of digits) if

abcd... = pow(a,n) + pow(b,n) + pow(c,n) + pow(d,n) + .... """
def armstrong(n:int)->bool:
    temp = n
    dn = 0
    while (temp > 0):
        dn+=1 
        temp//=10
    temp = n
    arm = 0
    while(temp > 0):
        arm += (temp%10)**(dn)
        temp//=10
    return arm==n
print(armstrong(153))