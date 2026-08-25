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
