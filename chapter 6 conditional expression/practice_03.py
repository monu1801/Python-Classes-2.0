text = input("enter your text\n")

if("make a lots of money" in text):
  spam = True
elif("subscibe this" in text):
  spam = True
elif("click this" in text):
  spam = True
else :
  spam = False
if (spam) :
   print("this is a spam")
else:
  print("this is not a spam")