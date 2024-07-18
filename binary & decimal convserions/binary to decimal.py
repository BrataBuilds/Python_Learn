bin_input = input('Enter your 8-bit binary :')
if len(bin_input)!= 8:
    print(len(bin_input))
    raise ValueError('Sorry binary is not 8 bit')

bin_array = list(bin_input)
# 128 64 32 16 8 4 2 1
decimal = 0
factor = 128
for i in bin_array:
    j = int(i)
    decimal_cache = j*int(factor)
    # print(decimal_cache)
    decimal += decimal_cache
    factor /= 2
print(f"Decimal of {bin_input} is {decimal}")