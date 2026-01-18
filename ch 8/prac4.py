# read a file named story.txt and print the full content
with open("story.txt","r")as f:
    data = f.read()
    print(data)