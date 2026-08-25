# tuples = ordered but immutable

tup = (True,74,"hello",(False,32.3),[6+7j])
print(tup)

print(tup[0])

# tup[0] = "hello" typeerror

print(tup[::-1]) # reverse

for i in tup:
    print(i,type(i))

tup1 = (1,20,30,4,5)
print(max(tup1))
print(min(tup1))

tup2 = (8,20,60,9,7)
print(tup1,tup2)

# del tup2

# len(tup2)  name error

print(len(tup1))

print(60 in tup1) # false

# list1 = [["hello",True],[False,76],["world",None]]
# #print(list1)

# for i in list1:
#     for j in (i):
#         print(j)
# # print(i)

# num = [1, 2, 3, 4, 5]
# find the largest element

# num = [534, 1, 2000, 3, 63]

# largest = num[0]

# for i in num:
#     if (i > largest):
#         largest = i

# print(largest)

# for i in range(0, len(num)):
#     if (num[i] > largest):
#         largest = num[i]
        
# print(largest)

# num = [4,5,19,20,8]
# smallest = num[0]

# for i in range(0,len(num)):
#     if (num[i] < smallest):
#         smallest = num[i]
# print(smallest)

num = [4,115,19,20,8]
smallest = num[0]

for i in num:
    if (i < smallest):
        smallest = i
print(smallest)
