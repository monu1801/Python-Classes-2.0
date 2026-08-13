# WRITE A PROGRAM TO CREATE A DICTIONARY OF HINDI WORDS WITH VALUES AS THEIR ENGLISH TRANSLATION PROVIDE USER WITH AN OPTION TO LOOK IT UP

myDict = {
      "kalam" : "pen" ,
      "chabhi" : "keys" ,
      "kagajak" : "paper" ,
}

a = input("enter your hindi words/n ")
# print("the meaning of your word is:",myDict[a])

# Below line will not throw an error if the key is not present in the dictionary 
print("the meaning of your word is:",myDict.get(a))