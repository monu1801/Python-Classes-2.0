# map ;- executes a specified function for each of the item of an iterable 

# list1 = [100,200,300,400,500]
# list2 = [1,2,3,4,5]

# def sum(a, b):
#     return a + b

# total =list(map(sum,list1,list2))       # method1

# total =list(map(lambda x, y: x + y, list1, list2))          # method2

# print(total)


# name = "coding age"

# final_string = list(map(lambda x : x.upper(), name))
# print(final_string)

# REDUCE :- its applies a binary function cumulatively to the items of an iterable from left to right , reducing the entire sequence down to a single final value.

# from functools import reduce

# lis = [1,2,3,4,5]

# ans = reduce(lambda x, y : x + y , lis)

# print(ans)

# list1 = [1,2,3000,4,500]

# largest_num = reduce(lambda x , y: x if x > y else y, list1)
# print(largest_num)

# course = ["python","full stack","development"]

# final_course = reduce(lambda x,y: x + " " + y , course)
# print(final_course)

# # factorial
# def factorial(n):
#     return reduce(lambda x, y: x * y, range(1, n + 1))

# print(factorial(5))

# # fibonacci

# def fib(n):
#     if n == 0 or n == 1:
#         return 1
#     else:
#         return fib(n - 1) + fib(n -2)

# fibo = lambda n: 1 if n <= 1 else fibo (n-1) + fibo(n-2)


#  Filter :- it is used to filter elements from an iterable based on some certains conditions

list2 = [1,2,3,4,5]
even_list = list(filter(lambda x: x % 2 == 0 , list2 ))
print(even_list)

name = ["abcd" , "xyz" , "pqrs"]
final_name = list(filter(lambda x :len(x) < 4 , name))
print(final_name)


# Iterator and generator

# iterator >> is an object that is used to iterate over an iterable object

lis = [1, 2, 3, 4, 5]

a = iter(lis)
print(next(a))
print(next(a))
print(next(a))
print(next(a))
print(next(a))

course = "python full stack"

# try except


s = iter(course)
while True:
    try:
        ans = next(s)
        print(ans)
    except StopIteration:
        break
    


# error handling
# custom error
# try:
#     tup = (1, 2, 3, 4, 5)
#     tup[0] = "hello"
#     print(tup)
# except:
#     print("This is an error")
    
# # python error
# tup = (1, 2, 3, 4, 5)
# tup[0] = "hello"
# print(tup)

name = "suraj"

ans = iter(name)
next(ans)  # s
next(ans)  # u
next(ans)  # r

# Generator >> generator is a type of function which does not return a single value, instead return an iterator object
# yield

# print
# return
# yield


# Backend database connection
def square_generator(n):
    for i in range(1, n + 1):
        yield i ** 2
        
ans = square_generator(5)

print(next(ans))
print(next(ans))
print(next(ans))
print(next(ans))
print(next(ans))