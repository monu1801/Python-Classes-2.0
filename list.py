## LIST = List is an ordered collection of elements that can be any type.
## List are mutable

# lis = ["hello", 75 , 75.8 , True , None , 4+ 5j ]
# print(lis[0])
# print(lis[1])

# lis[0] = "world"
# print(lis)

# lis = [True,False,87,987.99,]
# lis.append(123)
# print(lis)

# lis1 = ["hello",True]
# lis2 = ["world",False]

# lis1.extend(lis2)
# lis2.extend(lis1)
# print(lis1)
# print(lis2)

## REPETATION OPERATION

#print("hello " * 5 )

# ## swallo copy

# # lis = [1 , 2 , 3]
# # b = lis
# # b[0] = 8
# # print(b)
# # print(lis)

# # deep copy
# # lis1 = [6 ,7 , 9]

# # b = lis1.copy()
# # lis1[0] = False

# # print(b)
# # print(lis1)

# ''' sorting list'''

# # lis2 = [ 2 , 4 , 6 , 1 , 3]
# # print(sorted(lis2))
# # lis2.sort()
# # print(lis2)

# lis = ["web-dev",'algorithm','algorithm','algorithm','algorithm']

# print(lis.index("algorithm")) = ["web" , "suraj" , "kumar" , "database"]
# print(lis.index("suraj"))
# print(lis.count("suraj"))
# lis.remove("suraj")
# del lis
# lis.clear()
# lis.pop() #remove last element from index
# lis.pop(2) #remove second last element from index

# price = [10,20,30,40]
# double = []

# for i in price:
#     double.append(i * 2)
# print(double)

# print([i * 2 for i in price])

# lis1 = [[1,2,3],[4,5,6]]
# ans = []

# for i in lis1[0]:
#     for j in lis1[1]:
#         ans.append([i,j])
# print(ans)

# lis = [[1, 2, 3], [4, 5, 6]]

# for i in lis[0]:
#     for j in lis[1]:
#         print([i,j])

''' stack and queue '''

'''stack -> Last in first out, The last element added to the stack will be removed first.'''
'''queue -> first in first out, Orderly sequence manner'''

lis = [1, 2, 3, 4, 5]
lis.pop()  # 5 -> last in first out

from queue import Queue
shop = Queue()

shop.put("1")
shop.put("2")
shop.put("3")
shop.put("4")

print(shop.get())

'''stack and queue'''
from collections import deque
another_shop = deque()
another_shop.append("1")
another_shop.append("2")
another_shop.append("3")
another_shop.append("4")
another_shop.append("5")

print(another_shop.popleft())  # queue -> 1 -> FIFO
print(another_shop.pop())  # stack -> 5 -> LIFO