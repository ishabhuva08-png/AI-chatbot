#print how many lines are present in story.txt

with open("story.txt","r")as f:
    listoflines = f.readlines()
    print("Output of readlines function",listoflines)
    print("Number of lines in file",len(listoflines))