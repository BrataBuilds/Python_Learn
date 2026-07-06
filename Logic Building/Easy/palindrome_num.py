"""Check if a given number is palindrome"""
num = int(input())
temp =  num
rev = 0
while (temp > 0):
    rev = rev * 10 + temp % 10
    temp //=10
if rev==num:
    print("Palindrome number")
else:
    print("Not a palindrome number")