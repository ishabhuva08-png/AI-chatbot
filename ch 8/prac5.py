# read only the first line of bio.txt
with open("story.txt","r")as f:
    line1 =f.readline()
    print("Line 1",line1)