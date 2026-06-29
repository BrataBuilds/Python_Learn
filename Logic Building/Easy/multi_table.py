# Print the multiplication table of a number
def mult_table(n: int, r=10):
    for i in range(1,r+1):
        print(f"{n}x{i}={n*i}")
mult_table(7)