#print("Hello, World!")

#concatination of String

# firstName = "monu"
# lastName = "kumar"
# print(firstName+lastName)

#sentence = "i am the student"
# print(sentence[0])
# print(sentence[0:8:2])
# print(sentence[-4])
# print(sentence[0:])
# print(sentence[0::])
# print(sentence[::1])
# print(sentence[::-1])
# sentence.replace("student" , "teacher")
# old = sentence
# print(old)

# search_word = "the"

# if search_word in sentence:
#     print("exist")
# else:
#     print("doesnt exist")

# str1 = "hello"
# str2 = "hello"

# str1 = str2

# names = ["ayush","topi","bunty"]
# sorted(names)

# username = ["a","b","c"]
# finding = input("enter a username : ")
# if finding in username:
#     print("username already exist")
# else:
#     print("username available")

# inputStr = "     monu      "
# print(inputStr)
# print(inputStr.strip())

# data = "hello,boy,hii,python"
# print(data.split(","))

# ESCAPE SEQUENCE == SPECIAL COMBINATION OF CHARACTER USED IN THE STRING LIKE \n , \t , "" , \r

# \n  next line

# print("i am student\ni am learning python")

# \t to create a table
# print("name\tage\tgrade\nmonu\t25\tc\naman\t23\tb\nankit\t67\ta")

#file_path = //Users//monukumar//Desktop//wallpaper 2.0//akaza-upper-moon-3840x2160-25607.jpg

# \r carriage returns - moves the cursor to the beginning of lines

# sen = "i am a \r student"
# print(sen)

# name = "monu"
# print(f"my name is {name}")

# word = "learning python"
# print(word.startswith("l"))
# print(word.startswith("b"))

# print(word.endswith("n"))
# print(word.endswith("e"))

# username = "topi@123"
# username.isalnum()

# username = "topi"
# username.isalnum()


# num = int(input("enter a number : "))
# sum = 0
# while(num > 0):
#     A = num % 10  
#     sum = sum + A
#     num = num // 10
# print(sum)

num = int(input("Enter a number: "))

binary = ""

while num > 0:
    rem = num % 2
    binary = str(rem) + binary
    num = num // 2

print("Binary:", binary)