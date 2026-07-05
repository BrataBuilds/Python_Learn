"""Program to find LCM of two numbers"""
a = 10
b = 5
for i in range(max(a,b),a*b+1):
    if (i%a==0 and i%b==0):
        lcm = i
print(lcm)