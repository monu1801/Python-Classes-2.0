# Functions >> blocks of code that performs some specific computations, it keeps your code neat and clean, organize and reusable
# DRY Principle >> Do not Repeat Yourself

# inbuilt function, user-defined

# import math as m

# a = 5.43
# m.floor(a)

# m.ceil(a)

# m.floor(16.98)

# # print(f"Hello, {name}")  # 10

# # syntax

# '''
#     def function_name():  parameter and arguments
#         // code
        
#     function_name() -> calling the function
# '''

# def greet():
#     print("Hello, World")
#     greet()

# def func():
#     print("I am learning functions")
    
# func()

# def greet(name):  # name -> parameter
#     print(f"Hello, {name}")
    
# greet("topi")  # argument


# lis = [3.3,2,"hello",True, [5,False]]


# YIELD HW


# variable length arguments

# def sum(*args):
#     ans = 0
#     for i in args:
#         ans = ans + i
#     print(ans)

# sum(1,2,3,4,5)

#find_lis = [4,5.4,[1,2,3],{4,6,7}]

def found(*num):
    for i in num:
        if type(i) == int:
            print(i)
found(4,3,["true",4])


# def kwargs_arguements(**kwargs):
#     print(kwargs)
#     print(kwargs.items())
#     print(kwargs.keys())
#     print(kwargs.values())

#     for i in kwargs:
#         print(i) # keys
#         print(kwargs[i]) # values

# kwargs_arguments(a = 3, b = "hello", c = True , d = None)

# # kwargs_arguements(a = 3,b = "hello" , c = True , d = None)


# def kwargs_arguments(**kwargs):
#     for i in kwargs.keys():
#         if type(kwargs[i]) == list:
#             print(kwargs[i])

# kwargs_arguments(a = 2, b = [5.4,True] , c = 4.3 , d = False)


# lambda function

def square(x):
    print(x * x)

# Function as a variable
# Anonymous function
square1 = lambda x: x * x

print(square1(5))

def is_even(n):
    if n % 2 == 0:
        print("Even")

is_even1 = lambda x: x % 2 == 0
print(is_even1(4))

lis = ["abc", "ad", "a"]
lis.sort()
print(lis)

sorted_lis = sorted(lis, key=lambda x: len(x))
print(sorted_lis)

dict1 = {"a": 3, "d": 7, "c": 1}
new_dict = (sorted(dict1.values()))
print(new_dict)

set1 = {1, 4, 2}
new_set = set(sorted(set1))
print(new_set)
