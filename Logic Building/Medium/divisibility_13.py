"""Given a number s represented as a string, determine whether the integer it represents is divisible by 13 or not."""
def divisibility_13(num: str)->bool:
    """A number is divisible by 13 if and only if the alternating sum of its 3-digit blocks, 
    taken from right to left, is divisible by 13."""
    s=0
    j = 0
    for i in range(len(num),0,-3):
        start = i-3
        end = i
        if i-3<0:
            start=0
            end= i
        if j%2==0:
            s -= int(num[start:end])
        else:
            s += int(num[start:end])
        j+=1
    return s%13==0
print(divisibility_13("2911285"))
