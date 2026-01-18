# create a program using global keyword to modify a variable from inside a function.
count = 10
def change_count():
    global count
    count = 20
    print("inside global:",count)
change_count()
print("outside global :",count)