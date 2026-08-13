# creating an empty set
b = set()
print(type(b))

# adding value to an empty set
b.add(4)
b.add(4)
b.add(5)
b.add(5)
b.add(4) # adding a value repeatedly does not changes a set
b.add((4,5,6)) 
print(b)

## Accessing Elements
# b.add({4,5}) # cannot add list or dictionary to sets

#length of the set
print(len(b)) # print the length of this set 

# removal of an item 
b.remove(4) # remove 4 from set b
# b.remove(16) # throws an error while trying to remove 16 ( which is not present in the set)
print(b)

print(b.pop()) # randomly remove an element in the set
print(b)
print(b.clear())
print(b)
