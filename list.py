"""
fruits = ["apple", "banana", "orange"]
print(fruits[:1])
fruits.append("mango")
print(fruits)
"""

student = {
    "name" : "Alice",
    "age" : 20,
    "city" : "Bangkok",
    "Pet" : ["Dog", "Cat"]    
}
print(student)
print(student["Pet"][1])

student.update({"country" : "Thailand"})
print(student)
print(student.keys())
print(student.values())
print(student.get("Email"))
for k, v in student.items():
    print(k, v)
for k in student.keys():
    print(k)