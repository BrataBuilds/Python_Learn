decimal =int(input('Enter your decimal: '))
if decimal > 128:
    raise ValueError("Not a valid decimal")

def convert(decimal_input):
    binary_list = []
    factor = 128
    bin_factor = 0
    bin = ''
    while len(binary_list) !=8:
        if decimal_input < factor:
            binary_list.append(0)
        elif decimal_input%factor == 0:
            binary_list.append(1)
            decimal_input = decimal_input%factor
        elif decimal_input%factor != 0:
            binary_list.append(1)
            decimal_input = decimal_input%factor
        factor /= 2   
    for i in binary_list:
        bin += str(i)
    return bin
print(f'Binary of {decimal} is {convert(decimal)}')

