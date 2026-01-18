# write a program to read a text from given file certificate.txt and find whether it cintains the word live.
file = open("certificate.txt","r")
data = file.read()
data = data.lower()

if"live"in data:
    print("YEs live word is present in the file")
else:
    print("no")
