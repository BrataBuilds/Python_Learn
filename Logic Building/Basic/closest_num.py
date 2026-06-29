'''
Given two integers n and m (m != 0). 
Find the number closest to n and divisible by m. 
If there is more than one such number, then output the one having maximum absolute value.
'''
n = int(input("Enter a number: "))
m = int(input("Enter a number: "))

# Naive approach
res = []
for i in range(1,abs(n)+abs(m)):
    if (i%m==0):
        res.append(i)
abs_l = lambda x:abs(x)
r = max(map(abs_l, res))
if (r>abs(n)):
    if (r-abs(n))>(abs(n)-(r-abs(m))):
        r = r-abs(m)
if (n<0 or m<0) and not (n<0 and m<0):
    r = -r
print(r)

# O(1) approach
q = n//m
r=m*q
if (r>abs(n)):
    if (r-abs(n))>(abs(n)-(r-abs(m))):
        r = r-abs(m)
if (n<0 or m<0) and not (n<0 and m<0):
    r = -r
print(r)


