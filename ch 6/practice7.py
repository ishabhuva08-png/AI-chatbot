# write a program to print the multiplicatin table of any number using a while loop.

n = int(input("Enter a number:"))
i = 1

while i<=10:
    print(f"{n} * {i} = {n*i}")
    i+=1