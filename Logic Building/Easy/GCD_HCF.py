"""HCF (Highest Common Factor) of two numbers is the largest number that divides both of them. """
a = 20
b = 28
i = 1
hcf = 1
for i in range(2,min(a,b)+1):
    if (a%i==0 and b%i==0):
        hcf = i
print(hcf)