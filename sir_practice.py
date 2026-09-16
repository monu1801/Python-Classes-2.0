# ## MOVE ZERO TO THE END  ----------------------------

# # GIVEN 

# # num = [0,5,6,8,0,2,0]

# # ans = []

# # for i in num:
# #     if i != 0:
# #         ans.append(i)

# # for i in num:
# #     if i == 0:
# #         ans.append(i)

# # print(ans)

# # find a number where is a prime or not   ------------------------

# # n = int(input("enter a number : "))
# # prime = True

# # for i in range(2, n):
# #     if n % i == 0:
# #         prime = False

# # if prime:
# #     print("Prime")
# # else:
# #     print("Not Prime")

# # CHECK A LIST WHERE IS SORTED OR NOT   --------------------------

# # lis = [1,2,3,4,5]

# # for i in range(len(lis)-1):
# #     if lis[i] > lis[i+1]:
# #         print("not sorted")
# #         break
# # else:
# #     print("sorted")

# # print integer and float number present in a list -------------------------

# # lis = [1,2,4.3,"hello",True]
# # num = []

# # for i in lis:
# #     if (type(i) == int or type(i) == float):
# #         num.append(i)

# # print(num)

# # print sum of int and float number present in list -----------------------

# #. method 1

# # lis = [1,2,4.3,"hello",True]
# # sum = 0

# # for i in lis:
# #     if (type(i)==int or type(i)==float):
# #             sum = sum + i

# # # print(sum)

# #  method 2

# # def func(a,b):
# #     print(a + b)

# # # infinite arguments

# # def sum(*args):
# #     sum = 0
# #     for i in args:
# #         sum = sum + i
# #     print(sum)

# # sum(1,2,3,4)

# # cout even and odd digits present in number ----------------------

# # num = 123456

# # odd = 0
# # even = 0

# # while num > 0:
# #     digit = num % 10
# #     if digit % 2 == 0:
# #         even = even + 1
# #     else:
# #         odd = odd + 1
# #     num = num // 10
# # print(even)
# # print(odd)

# # 1. count a particular number
# # count a particular Digit 
# # def countDigit(n, digit):

# # Example :
# # countdigit (1223342, 2)

# # output: 3
# def countDigit(number, digit):
#     counter = 0 

# digit = 0

# while number > 0:
#     LastDigit = number % 10
#     if (LastDigit == digit):
#             counter = counter + 1 
#     number = number // 10 
# print(counter)

# countDigit(4734242347, 4)


# 2. hmm dusra wala nhi banaye hai 
# 3. find the factor of digit
# ans=def countFactor(n):

#     for i in range(1, n + 1):
# #         if (n % i == 0 ):
# #             print(i)    

# # countFactor(12)  

# # 3.Move all zeros to the end  -------------------------
# lis = [4, 0, 5, 6, 0, 0]


# for i in lis:
#     if i == 0: 
#         lis.remove(i) # remove all the zeros
#         lis.append(i)

# print(lis)

# # 4.find the common element   ----------------------------

# a = [1, 2, 3, 4, 5]
# b = [3, 4, 5, 6, 7]
# c = []
# for i in a:
#     for j in b:
#         if i == j:
#             c.append(i)

# print(c)

# # sum of digit of a number ------------------
# num = int(input("enter a number : "))

# sum = 0

# while num > 0:  
#     digit = num % 10
#     sum = sum + digit
#     num = num // 10

# print(sum)

# armstrong number ------------------

num = int(input("Enter a number: "))
temp = num
n = len(str(num))
sum = 0

while temp > 0:
    digit = temp % 10
    sum += digit ** n
    temp //= 10

if sum == num:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")


