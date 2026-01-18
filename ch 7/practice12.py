#write a program with a local a variable score inside a function and a global one outside.

score=50
def show_score():
    score = 80
    print("Local score:",score)
show_score()
print("Global score:",score)