# write a program to find greatest of four number entered by the user
a = int(input("enter the num1: "))
b = int(input("enter the num2: "))
c = int(input("enter the num3: "))
d = int(input("enter the num4: "))

if a > d :
    f1 = a
else :
    f1 = d
if b > c :
    f2 = b
else :
    f2 = c
if f1>f2:
    print(str(f1) + " is the greatest")
else :
    print(str(f2) + " is the greatest")

    
    


