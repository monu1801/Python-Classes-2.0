# check a number even or odd ---------------------------------
# num = int(input("enter a number : "))

# if num % 2 == 0:
#     print("even")
# else:
#     print("odd")

# print positive , negative or zero a number     ---------------------

# num = int(input("enter a number : "))

# if num < 0:
#     print("negative")
# elif num > 0:
#     print("positive")
# else:
#     print("zero")

# larger of two number    -------------------------

# num1 = int(input("enter a number : "))
# num2 = int(input("enter a number : "))

# if num1 > num2:
#     print(num1)
# else:
#     print(num2)

# print 1 to n     --------------------------

# num = int(input("enter a number : "))

# for i in range(0,num):
#     print(i)

# sum of 1 to n

# num = int(input("enter a number : "))
# sum = 0
# for i in range(0,num):
#     sum = sum + i
# print(sum)

# count even or odd       ---------------------------

# num = [2 , 3 , 4 , 5 , 6 ]

# even = 0
# odd = 0

# for i in num:
#     if i % 2 == 0:
#         even = even + 1
#     else:
#         odd = odd + 1

# print("even number ",even)
# print("odd number ",odd)

# find largest and smallest in a list     --------------------------

# num = [2 , 30 , 4 , 50 , 6 ]

# largest = num[0]

# for i in num:
#     if i > largest:
#         largest = i
        
# print("largest:", largest)

# #nums = [10, 25, 7, 45, 18]

# smallest = num[0]

# for i in num:
#     if i < largest:
#         largest = i

# print("smallest:", smallest)

# reverse a list.              -------------------------

# num = [1,2,3,4,5]

#method 1

# new = []

# for i in num:
#     new.insert(0,i)

# print(new)

# # method 2

# print(num[::-1])

# find the largest number      -----------------------------

# lis = [1,8,3,4,5,7]
# largest = lis[0]
# for i in lis:
#     if i > largest:
#         largest = i
# print(largest)

# find largest and second largest number  -------------------------

# num = [1 , 10 , 4 , 20]

# largest = num[0]
# second_largest = num[0]

# for i in num:
#     if i > largest:
#         largest = i

# print(largest)

# for i in num:
#     if (i > second_largest and i != largest):
#         second_largest = i
    
# print(second_largest)

# count even and odd number in a list --------------------

# lis = [4, 7, 2, 9, 1]

# even = 0
# odd = 0

# for i in lis:
#     if i % 2 == 0:
#         even = even + 1
#     else:
#         odd = odd + 1

# print(odd)
# print(even)

# Find the sum of all numbers in a list -------------------------

# lis = [1, 4, 7, 8, 10, 13]

# sum = 0

# for i in lis:
#     sum = sum + i

# print(sum)

# Create a new list containing only the even numbers.  --------------------

# lis = [1, 4, 7, 8, 10, 13]

# even_num = []
# odd_num = []

# for i in lis:
#     if i % 2 == 0:
#         even_num.append(i)
#     else:
#         odd_num.append(i)

# print(even_num)
# print(odd_num)

# Reverse a list using a loop. ---------------------------------

# lis = [1, 4, 7, 5, 8, 10,]

# reverse = []

# for i in range(len(lis) - 1, -1, -1):
#     reverse.append(lis[i])

# print(reverse)

# find duplicate number in a list. ---------------------------

# lis = [1, 2, 3, 4, 3, 2]

# duplicate = []

# for i in lis:
#     if lis.count(i) > 1:
#         if i not in duplicate:
#             duplicate.append(i)

# print(duplicate)

# Reverse a list using a loop.
# Check whether a list is sorted or not.
# Find the duplicate elements in a list.
# Find the smallest element without using min().
# Count how many times a particular number appears in a list.

# 🔴 Level 3 — Logic Building

# Reverse a number using a while loop.
# Check whether a number is a palindrome.
# Convert a decimal number into binary using a loop.
# Convert a binary number into decimal without using int(binary, 2).
# Print all prime numbers from 1 to 100.
# Find the sum of digits of a number.
# Find the number of digits in a number.
# Print the Fibonacci series.
# Implement bubble sort using loops.
# Find the missing number from a list.

# Find the smallest element without using min(). --------------------

# lis = [4, 7, 2, 9, 1]

# smallest_num = lis[0]

# for i in lis:
#     if i < smallest_num:
#         smallest_num =  i

# print(smallest_num)


# num = int(input("enter a number : "))
# sum = 0
# n = len(str(num))
# original = num

# while num > 0:
#     last_digit = num % 10
#     sum = sum + last_digit**n
#     num = num // 10

# if sum == original:
#     print("armstrong number")
# else:
#     print("not a armstrang number")


a = 5

a = 9

print(a)
print(a)