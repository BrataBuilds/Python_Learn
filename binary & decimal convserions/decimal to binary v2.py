'''
TODO: 
1. To make a program that converts a decimal number base 10 to binary without using the built-in function
2. Improve on the first version by removing 128 limit but making sure
FIX : Use a standard formula to use 64-bit conversion, however the limit must stay
'''
# WARNING : 64-BIT LIMIT, READ AS 2**64
decimal_input =int(input('Enter your decimal: '))
limit_64_bit = 9223372036854775807
if decimal_input > limit_64_bit:
    raise ValueError("Outside range of 64-bit")
decimal_list = list(str(decimal_input))
decimal_factor = decimal_input
bin_list =[]
while len(bin_list) != 64:
    bin_list.append(1 if decimal_factor >= limit_64_bit else 0)
    if decimal_factor >= limit_64_bit:
        decimal_factor %= limit_64_bit
    limit_64_bit /= 2

# Adds spacing after every 8 bits.(OPTIONAL STEP)    
bin_result = ''
for i in range(0,len(bin_list)):
    bin_result += str(bin_list[i])
    if (i+1) % 8 == 0:
        bin_result += ' ' 
print(f'Binary of {decimal_input} is {bin_result}')

