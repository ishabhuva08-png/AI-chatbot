# write a program that prints the sum of first a natural numbers.
#for example,if n = 5,then output should be 1 + 2 + 3 + 4 + 5 =15.


n = int(input("enter a number:"))
sum = 0

while n>=1:
    sum+=sum
    n-=1

print("sum=",sum)
print("n= ",n)
