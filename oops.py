# OOPS - object oriented programming 

# a = 5
# print(type(a))

# # class , object

# # class is a user defined blueprint or template used to create objects


# radius = int(input("enter a radius"))
# area = 3.14 * (radius ** 2)
# print(area)

# perimeter = 2 * 3.14 * radius 
# print(perimeter)

# class Circle:

#     def area(self,radius):
#         ans = 3.14 * (radius ** 2)
#         print(ans)

#     def perimeter(self,radius):
#         ans = 2 * 3.14 * radius
#         print(ans)

#     def diameter(self,radius):
#         ans = 2 * radius
#         print(ans)

# my_circle = Circle()

# my_circle.area(5)
# my_circle.perimeter(15)
# my_circle.diameter(25)

# class Car:

#     def accelerated(self):
#         print("Accelerate the car")

#     def brake(self):
#         print("stop the car")

#     def clutch(self):
#         print("stop the acceleration")

# my_car = Car()

# my_car.accelerated()
# my_car.brake()

# class Rectangle:

#     def area(self,lenght,breath):
#         ans = lenght * breath
#         print(ans)

#     def perimeter(self,lenght,breath):
#         ans = 2 * (lenght + breath)
#         print(ans)

# my_rectangle = Rectangle()
# my_rectangle.area(5,6)
# my_rectangle.perimeter(6,6)

# class Sqaure :

#     def area(self,lenght):
#         ans = lenght * lenght
#         print(ans)

#     def perimeter(self,lenght):
#         ans = 4 * lenght
#         print(ans)

# my_sqaure = Sqaure()
# my_sqaure.area(10)
# my_sqaure.perimeter(15)


#. -------------------- USING INIT FUNCTION -----------------------------------

# class Sqaure :
#     def __init__(self, lenght):
#         self.lenght = lenght
        
#     def area(self):
#         ans = self.lenght * self.lenght
#         print(ans)

#     def perimeter(self):
#         ans = 4 * self.lenght
#         print(ans)

# my_sqaure = Sqaure(10)
# my_sqaure.area()
# my_sqaure.perimeter()

# another_sqaure = Sqaure(20)
# another_sqaure.area()
# another_sqaure.perimeter()

class Rectangle:
        def __init__(self , lenght : int , breadth : int):
            self.lenght = lenght
            self.breadth = breadth

        def area(self):
            ans = self.lenght * self.breadth
            print(ans)

        def perimeter(self):
            ans = 2 * (self.lenght + self.breadth)
            print(ans)

my_rectangle = Rectangle(8,9)
my_rectangle.area()
my_rectangle.perimeter()

another_rectangle = Rectangle(10,10)
another_rectangle.area()
another_rectangle.perimeter()

# class List:

#         def __init__(self,lis):
#                 self.list = lis

#         def even(self):
#             ans = []
#             for i in self.list:
#                 if ( i % 2 == 0):
#                     ans.append(i)
#             print(ans)

#         def odd(self):
#             ans = []
#             for i in self.list:
#                 if ( i % 2 != 0):
#                     ans.append(i)
#             print(ans)

# myList = List([1,2,3,4,5])
# myList.odd()
# myList.even()

class Student:

    def __init__(self, name : str, roll : int , marks : list[int])  ->None:
        self.name = name
        self.roll = roll
        self.marks = marks

    def calculate_total(self) -> float:
        ans: float = 0
        for i in self.marks:
            ans = ans + i
        return ans

    def calculate_percentage(self) -> float:
        total_marks : float = self.calculate_total()
        percentage: float = (total_marks / 500) * 100
        return percentage

    def get_grade(self) -> str:
        percentage: float = self.calculate_percentage()

        if percentage >= 80:
            return "A"
        elif percentage >= 60:
            return "B"
        elif percentage >= 50:
            return "C"
        elif percentage >= 40:
            return "D"
        else:
            return "FAIL"

#     def display_result(self) -> dict:
#         name