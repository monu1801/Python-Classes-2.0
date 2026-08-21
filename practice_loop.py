# for i in range(1 ,10):
#     print(i)

# for i in reversed(range(1 , 10)):
#     print(i)

# for i in range(1,50):
#     if i % 2 == 0:
#         print(i)

# for i in range(1,50):
#     if i % 3 == 0 and i % 2 != 0:
#         print(i)

# number = int(input("Enter a number : "))
# for i in range(1,11):
#     print(number , "x" ,i , "=" ,number * i)

# sum = 0
# for i in range(0,101):
#     sum = sum + i
# print("sum =",sum)

# sum = 0
# for i in range(0,101):
#     if i % 2 == 0:
#         sum = sum + i
# print("sum =",sum)

## sum of digits

# num =int(input("Enter a number : "))

# ans = 0

# while(num > 0):
#     lastDigit = num % 10
#     ans = ans + lastDigit
#     num = int(num/10)

# print(ans)

## factorial of a number 

# num = int(input("enter a number : "))
# ans = 1
# for i in range(1,num):
#     ans = ans * i
# print(ans)

# a = int(input("enter a value of a : "))
# b = int(input("enter a value of b : "))

# c = (a**b)

# print(c)

## sum of even number

# sum = 0
# for i in range(1,101):
#     if i % 2 == 0:
#         sum = sum + i
# print(sum)

# num = 5
# for i in range(1,11):
#     print(num ,"x" ,i , "=" , num * i)

# # l1 = [ 2, 3 , 98 , 789.9]
# # l1.reverse()
# print(l1)

num = int(input("enter a number : "))
sum = 0
while(num > 0):
    A = num % 10
    sum = sum + A
    num = num // 10
print(sum)