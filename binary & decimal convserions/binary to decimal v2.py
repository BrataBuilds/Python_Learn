'''
TODO :
1. To make a program to convert a binary number to decimal base 10
2. Improve on the first iteration by making sure that there is no fixed value to the input string
3. Add Value Error to make sure input contains only 0s and 1s
FIX : 
Make it such that input is converted to a list and then you start converting the numbers from the end 
of the list
'''

binary_input = input("Enter a binary number : ")
binary_list = list(binary_input)
factor = 1
decimal = 0
for i in range(len(binary_list)-1,0,-1):
    # WARNING : Added value error for invalid binary inputs
    if (int(binary_list[i]) != 1 and 0) :
        raise ValueError("Given input is not a valid binary")
            
    decimal += int(binary_list[i])* factor
    factor *= 2
print(f"Decimal of {binary_input} is {decimal}")

