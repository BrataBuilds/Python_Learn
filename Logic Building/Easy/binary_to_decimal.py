n = "0011"
n = list(map(int,list(n)))
p = 0
d = 0
for i in n:
    d += (2**p)*i
    p += 1
print(d)