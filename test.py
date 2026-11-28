# reverse a number using loop. ------------------------------

# num = int(input("Enter a number: "))

# reverse = 0

# while num > 0:
#     rem = num % 10
#     reverse = reverse * 10 + rem
#     num = num // 10

# print("Reverse:", reverse)

# Check whether a number is a palindrome ---------------------------------------

# num = int(input("Enter a number: "))

# original = num
# reverse = 0

# while num > 0:
#     rem = num % 10
#     reverse = reverse * 10 + rem
#     num = num // 10

# if original == reverse:
#     print("Palindrome")
# else:
#     print("Not Palindrome")

# Convert a decimal number into binary using a loop. --------------------------------

# num = int(input("Enter a number: "))

# binary = ""

# while num > 0:
#     rem = num % 2
#     binary = str(rem) + binary
#     num = num // 2

# print(binary)

#Convert a binary number into decimal without using int(binary, 2).------------------

binary = int(input("Enter binary number: "))

decimal = 0
power = 0

while binary > 0:
    rem = binary % 10
    decimal = decimal + rem * (2 ** power)
    power = power + 1
    binary = binary // 10

print("Decimal:", decimal)
