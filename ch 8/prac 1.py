#write code to open a file named mydata.txt in read mode.
file = open("mydata.txt","r")
data = file.read()

print("Data of the file is:",data)