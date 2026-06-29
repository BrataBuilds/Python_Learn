# Swap two numbers 
# 1. Using a third variable
a = 10
b = 20
temp = a
a = b
b = temp
print(a,b)
# 2. Without using a third variable
c = 30
d = 40
d = c+d
c = d-c
d = d-c
print(c,d)