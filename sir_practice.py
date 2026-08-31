## MOVE ZERO TO THE END

# GIVEN 

# num = [0,5,6,8,0,2,0]

# ans = []

# for i in num:
#     if i != 0:
#         ans.append(i)

# for i in num:
#     if i == 0:
#         ans.append(i)

# print(ans)

# find a number where is a prime or not

# n = int(input("enter a number : "))
# prime = True

# for i in range(2, n):
#     if n % i == 0:
#         prime = False

# if prime:
#     print("Prime")
# else:
#     print("Not Prime")

# CHECK A LIST WHERE IS SORTED OR NOT

lis = [1,2,3,4,5]

for i in range(len(lis)-1):
    if lis[i] > lis[i+1]:
        print("not sorted")
        break
else:
    print("sorted")
