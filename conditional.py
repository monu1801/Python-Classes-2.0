# num = 18
# if num % 2 == 0:
#     if num % 4 == 0:
#         print("even and multiple of 4")
#     else:
#         print("The number is even.")
# else:
#     print("The number is odd.")

# mark = input("Enter your mark: ")
# grade = int(mark)
# if grade >= 90:
#     print("A")
# elif grade >= 80:
#     print("B")
# else:
#     print("C")

# email = input("Enter your email: ")
# if "@" in email:
#     print("Valid email address.")
# else:
#     print("Invalid email address.")

# name = input("Enter your name: ")
# print("student name is: " , name)

# name = input("Enter your name: ")
# if name == "":
#     print("Invalid name.")
# # else:
# #     print("Student name is: " , name)
# email = input("Enter your email: ")
# if "@" in email:
# # print("Valid email address.")
# # else:
# #     print("Invalid email address.")
#     password = input("Enter your password: ")
#     if len(password) >= 8:
#         print("user created successfully.")
#     else:
#         print("Invalid password. Password must be at least 8 characters long.")


# num = input("Enter a number: ")
# num1 = int(num)
# if num1 % 3 == 0 and num1 % 5 == 0:

#     print("number is valid")
# else:
#     print("number is invalid")

# num = input("enter your number: ")
# num1 = int(num)

# if num1 % 2 == 0:
#     if num1 % 6 == 0:
#         print("number is even and divisible by 6")
#     else:
#         print("number is even and not divisible by 6")
# else:
#     print("number is odd")

# check a triangle is acute , right or obtuse

angleA = int(input("enter a angleA: "))
angleB = int(input("enter a angleB: "))
angleC = int(input("enter a angleC: "))

if (angleA + angleB + angleC == 180):
# right angled triangle

    if (angleA == 90 or angleB == 90 or angleC == 90):
        print("right angled triangle")

# obtuse angled triangle
    if (angleA > 90 or angleB > 90 or angleC > 90):
        print("obtuse angled triangle")

# acute angled 
    if (angleA < 90 and angleB < 90 and angleC < 90):
        print("acute angled triangle")
else:
    print("cannot a triangle form")


