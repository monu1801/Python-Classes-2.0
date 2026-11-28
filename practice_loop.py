# for i in range(1 ,10):
#     print(i)

# for i in reversed(range(1 , 10)):
#     print(i)

# for i in range(1,50):
#     if i % 2 == 0:
#         print(i)

# for i in range(1,50):
#     if i % 3 == 0 and i % 2 != 0:
# #         print(i)

# # number = int(input("Enter a number : "))
# # for i in range(1,11):
# #     print(number , "x" ,i , "=" ,number * i)

# # sum = 0
# # for i in range(0,101):
# #     sum = sum + i
# # print("sum =",sum)

# # sum = 0
# # for i in range(0,101):
# #     if i % 2 == 0:
# #         sum = sum + i
# # print("sum =",sum)

# ## sum of digits

# # num =int(input("Enter a number : "))

# # ans = 0

# # while(num > 0):
# #     lastDigit = num % 10
# #     ans = ans + lastDigit
# #     num = int(num/10)

# # print(ans)

# ## factorial of a number ------------------------

# # num = int(input("enter a number : "))
# # ans = 1
# # for i in range(1,num):
# #     ans = ans * i
# # print(ans)

# # a = int(input("enter a value of a : "))
# # b = int(input("enter a value of b : "))

# # c = (a**b)

# # print(c)

# ## sum of even number ---------------

# # sum = 0
# # for i in range(1,101):
# #     if i % 2 == 0:
# #         sum = sum + i
# # print(sum)

# # num = 5
# # for i in range(1,11):
# #     print(num ,"x" ,i , "=" , num * i)

# # # l1 = [ 2, 3 , 98 , 789.9]
# # # l1.reverse()
# # print(l1)

# # num = int(input("enter a number : "))
# # sum = 0
# # while(num > 0):
# #     A = num % 10
# #     sum = sum + A
# #     num = num // 10
# # print(sum)

# ## binary to number

# # binary = int(input("enter the binary number : "))
# # num = 0
# # power = 1

# # while(binary > 0):
# #     lastdigit = binary % 10
# #     num = num + (lastdigit * power)
# #     power = power * 2
# #     binary = binary // 10
# # print(num)

# # num = int(input("Enter a number: "))

# # binary = ""

# # while num > 0:
# #     rem = num % 2
# #     binary = str(rem) + binary
# #     num = num // 2

# # print("Binary:", binary)

# ## ARMSTRONG NUMBER 

# #armstrong nummber

# # num = 153
# # original = num
# # ans = 0

# # while (num > 0):
# #     lastdigit = num % 10
# #     lastdigit **= 3
# #     ans += lastdigit
# #     num = num // 10

# # if (original == ans):
# #     print("armstrong number")

# # else:
# #     print("not a armstrong number")

# #ascending order without using sort or sorted ---------------------

# # lis = [2, 3, 5, 2, 7, 77]

# # left = 0
# # right = len(lis) - 1

# # while left < right:

# #     if lis[left] > lis[right]:
# #         lis[left], lis[right] = lis[right], lis[left]

# #     right = right - 1

# #     if right == left:
# #         left = left + 1
# #         right = len(lis) - 1

# # print(lis)

# #ascending order without using sort or sorted -----------------------

# lis = [ 2 ,3 , 5, 2 ,7 ,77]

# for i in range(0 , len(lis)):
#     for j in range(i + 1 , len(lis)):
#         if lis[i] > lis[j]:
#             temp = lis[i]
#             lis[i] = lis[j]
#             lis[j] = temp
# print(lis)

# fibonacci number -----------------------

# len = 10

# a = 0
# b = 1

# for i in range(0, len):

#     print(a)

#     c = a + b
#     a = b
#     b = c

count = 300
while(count < 1000):
    print(count)
    count = count + 1