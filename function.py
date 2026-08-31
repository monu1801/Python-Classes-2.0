# Functions >> blocks of code that performs some specific computations, it keeps your code neat and clean, organize and reusable
# DRY Principle >> Do not Repeat Yourself

# inbuilt function, user-defined

import math as m

a = 5.43
m.floor(a)

m.ceil(a)

m.floor(16.98)

# print(f"Hello, {name}")  # 10

# syntax

'''
    def function_name():  parameter and arguments
        // code
        
    function_name() -> calling the function
'''

def greet():
    print("Hello, World")
    greet()

def func():
    print("I am learning functions")
    
func()

def greet(name):  # name -> parameter
    print(f"Hello, {name}")
    
greet("topi")  # argument