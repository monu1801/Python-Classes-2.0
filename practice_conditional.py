
## CHECK A TRIANGLE IS ACUTE , OBTUSE OR RIGHT

# angleA = int(input("enter an angle A : "))
# angleB = int(input("enter an angle B : "))
# angleC = int(input("enter an angle C : "))

# degree =(angleA + angleB + angleC)

# if degree == 180:

# # ACUTE ANGLED TRIANGLE
#     if (angleA < 90 and angleB < 90 and angleC < 90):
#         print("acute angled triangle")

# # RIGHT ANGLED TRIANGLE        
#     if (angleA == 90 or angleB == 90 or angleC == 90):
#         print("right angled triangle")    

# # OBTUSE ANGLED TRIANGLE
#     if (angleA > 90 or angleB > 90 or angleC > 90):
#         print("obtuse angled triangle")
# else:
#     print("cannot be a triangle")

## CHECK A TRIANGLE IS EQUILATERAL , ISOSCELES OR SCALENE 

# sideA = int(input("enter a side A : "))
# sideB = int(input("enter a side B : "))
# sideC = int(input("enter a side C : "))

# if (sideA+sideB > sideC and sideB+sideC > sideA and sideC+sideA > sideB):

#     # EQUILATERAL

#     if(sideA == sideB == sideC):
#         print("equilatera triangle")

#     # ISOSCELES 

#     if(sideA == sideB or sideB == sideC or sideC == sideA):
#         print("isoscles triangle")

#     # SCALENE 

#     if(sideA != sideB != sideC):
#         print("scalene triangle")

# else:
#     print("cannot be a triangle")

## DETERMINE A LEAP YEAR

# year = int(input("enter the year : "))

# if (year % 4 == 0 and year % 100 != 0 or year % 400 == 0):
#     print("its a leap year")
# else:
#     print("its not a leap year")

## ATM MATHEMATICAL

# balance = int(input("enter the balance amount : "))
# withdrawl = int(input("enter the withdrawl amount : "))
# remainingBalance = int(balance - withdrawl)

# if (withdrawl > 0 and withdrawl % 100 == 0 and withdrawl < balance):
#     if (remainingBalance < 500):
#         print("low balance")
#     print("amount which is remain : ",remainingBalance)

## SIMPLE INTEREST

# p = int(input("Enter the principal : "))
# r = int(input("enter rate : "))
# t = int(input("enter the time : "))

# SI = (p*r*t/100)
# print(SI)
# if SI > 10000:
#     if p > 100000:
#         print("high interest")
# else:
#     print("low interest")

## COMPOUND INTEREST

# P = int(input("Enter the principal : "))
# R = int(input("Enter the rate : "))
# T = int(input("Enter the time : "))
# X = int(1 + R/100)**T

# A = P * X

# CI = A - P

# if CI > 50000:
#     print("high interest")
# elif CI > 10000:
#     print("medium interest")
# else:
#     print("low interet")   

## ROCK PAPER AND SCISSOR

# user1 = (input("enter a choice : "))
# user2 = (input("enter a choice : "))

# if user1 == user2:
#     print("It's a tie!")

# elif user1 == "rock" and user2 == "scissor":
#     print("Winner is: User 1")

# elif user1 == "paper" and user2 == "rock":
#     print("Winner is: User 1")

# elif user1 == "scissor" and user2 == "paper":
#     print("Winner is: User 1")

# else:
#     print("Winner is: User 2")

# SWAPPING TWO VARIABLES

# A = int(input("enter a value of A: "))
# B = int(input("enter a value of B: "))

# C = A
# A = B
# B = C

# print(A)
# print(B)

## how to find the last digit of a number

# num = int(input("Enter a number : "))
# A = num % 10
# print(A)









