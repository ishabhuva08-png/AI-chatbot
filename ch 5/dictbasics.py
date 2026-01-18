# dictionary basics

student = {
    "name" :"isha",
    "age" : "18",
    "city" : "ahmedabad",
    "roll no" :"06"
}

print(type(student))
print(student["name"])
print(student)
print(student["city"])
student["city"]="surat"
print(student)
student["fav sub"]="account"
print(student)
student.pop("fav sub")
print(student)
print(student.keys())
print(student.values())
print(student.items())
print(student.get("name"))
print(student.update({"city":"Dubai"}))