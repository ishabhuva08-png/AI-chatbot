class student:
    schoolname:"ABC school"
    def __init__(self,name,course):
       # print("whenever a new object is created i am called atomatically.")
       # print(self)
       self.name= name
       self.course= course
       print(self.name)
       print(self.course)
student1 = student("isha","bca") #init mathod is called
print("student1 name -",student1.name)
print("student1 course - ",student1.course)

student2 = student("Ankita","b.com")
print("student2 name -",student2.name)
print("student2 course -",student2.course)
        