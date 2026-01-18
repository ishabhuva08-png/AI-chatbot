# print a counddown before something "exciting" happends (like "launcing..."or "Happy New year!").

import time
count = int(input("Enter the counter num:"))

print("\n countdown starts now:")
for i in range(count,0,-1):
    print(i)
    time.sleep(1)

print("\n WOHOO! Happy New Year")