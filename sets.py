'''
Sets are collection of unique and unordered elements.
it doesnt allow duplicate elements, it does not maintain any order , it will not be indexed

'''

s = {} # dictionary
print(type(s))

s = {1,2,3,4}
print(type(s)) # set

s = {1,1,2,3,"hello","hello"}
print(s) # { 1,2,3,"hello"}

lis = [1,2,1,2,3,4,5]
s1 = set(lis)
print(s1)

s1 = {1,2.4,True,5+6j,None,"hello"}
print(s1)

# s2 = {1,2.4,True,5+6j,None,"hello",[False,"world"]}
# print(s2)  ## give error because a set cannot contain list due to its mutable 


s2 = {1,2.4,True,5+6j,None,"hello",(False,"world")}
print(s2)

for i in s2:
    print(i)

s2.add("python")
print(s2)

s2.remove("hello")
print(s2)

s2.update("25")
print(s2)

#del s2

s2.clear()

# union - combine elements from the two sets excluding duplicates - |
# intersection - only common elements between set - &
# difference - return the elements that is present in first set and not in second - -
# symmetric difference - return elements tha is present in either of set but not in both - ^

set1 = {"reading","writing","coding"}
set2 = {"cooking","reading","travelling","coding"}

print(set1 | set2)
print(set1 & set2)
print(set1 - set2)
print(set1 ^ set2)



