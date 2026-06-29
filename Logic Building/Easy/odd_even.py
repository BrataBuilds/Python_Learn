# Check if a number is odd or even
def odd_even(n: int):
    '''0 if even 1 if odd'''
    return n%2==0
if __name__=="__main__":
    n  = int(input("Enter a number: "))
    if odd_even(n):
        print("Even")
        
    else:
        print("Odd")