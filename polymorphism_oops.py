# Polymorphism >> poly means many and morphism means state/form

# print(len("hello"))
# print(len([1,2,3,4,5]))

# def sum(a,b):
#     return a + b

# print(sum(8,7))
# print(sum("hello","world"))

# polymorphism >> method overloading , overriding 

# method overload  -------   same class same function name with different argurement

class Student:

    def greet(self,name="", roll =""):
        print(f"welcome to the python class", name , roll)

student1 = Student()
student1.greet()
student1.greet("monu")
student1.greet("ayush","09")



