a = {
    "fast" : "in a quick mannner",
    "monu" : "a coder",
    "marks": [1,2,3] ,
    "anotherdict": {"cat" : "animal" } ,
    1 : 2
}

# dictionary methods

print(a.keys()) # prints the keys of the dictionary
print(a.values()) # prints the key of the dictionary
print(a.items()) # prints the (key , value) for all contents of the dictionary

print(a)
changesina = {
        "rahul" : "friend" ,
        "rohit" : "friend" ,
}
a.update(changesina) # update the dictionary by adding key-value pairs from updateDict
print(a)

print(a.get("monu")) # print value associated with key "monu"
print(a["monu"]) # print value assciated with key "monu"

# the diiference between .get and [] syntax in dictionaries ?
print(a.get("monu2")) # return none as monu2 is not present in the dictionary 
print(a["monu2"]) # a throws an error as monu2 is not present in the dictionary 