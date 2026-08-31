## DICTIONARY - it is a data structure which store the data in a key pair
## unordered and keys are immutable

# a = {"name" : "monu" , "country" :"india " , "marks":"[22,45,65]"}
# a.items()
# print(a)
# a.keys()
# print(a)
# a.update({"friend":"hero"})
# print(a)

d = {}
print(type(d))

d = {"name" : "monu", "age" : 24,"email": "ayush@gmail.com"}
print(d)

print(d["email"])

d["name"] = "ayush"
print(d)

# print(d[0]) error

d = {1:"hello"}
print(d)

d = {10.3:"hello"}
print(d)

d = {True:"hello"}
print(d)

d = {None:"hello"}
print(d)

d = {(1,2,3):(4,5,6)}
print(d)

#d = {[1,2,3]:(4,5,6)} error throw
#print(d)

d = {"name":[1,2,3,4,5]}
print(d)

# d = {{1, 2, 3}: "abc"}
# print(d)

# d = {{"123": "abc"}: "hello"}
# print(d)

# name = "hello"
# name[0] = "a"
# print(name)

# Hash -> 

print(d)
d.clear()
print(len(d))

d = {"name": "hello", "age": 24, "email": "ayush@gmail.com"}

print(d.keys())
print(d.values())

d1 = d.copy()
d1.clear()

d.pop("name")
print(d)

print(d.get("age"))

d2 = {"food": "pizza"}

d.update(d2)

print(d)

d.update({"name": "hello"})
print(d)

print(d1.fromkeys("name", 2))  # Existing dictionary, replace with the new dictionary
print(d1)

# List of students, students = ["ankit", "aman", "suraj"]
# Marks of students, marks = [89, 74, 10]

# dictionary of students and its marks, student: key, marks: value

students = ["ankit", "aman", "suraj"]
marks = [89, 74, 10]

student_details = {}

for student, mark in zip(students, marks):
    student_details[student] = mark
        
print(student_details)

print({student: mark for student, mark in zip(students, marks)})

for i in zip(students, marks):
    print(i)
