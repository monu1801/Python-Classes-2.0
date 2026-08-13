# Write a program to find out whether a student is pass or fail, if it require total 40% and at least 33% in each subject to pass.Assume 3 subject and take marks as an input from the user
sub1 = int(input("enter your marks of sub1 "))
sub2 = int(input("enter your marks of sub2 "))
sub3 = int(input("enter your marks of sub3 "))

if (sub1<33 or sub2<33 or sub3<33):
    print("you are fail due to less marks")
elif(sub1+sub2+sub3)/3 > 40:
    print("congratulation ! you passed the exam")
else:
    print("you fail")
           
        