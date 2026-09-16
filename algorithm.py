# BUBBLE SORT ALGORITHM

lis = [5,4,9,3,2,1,8]

for i in range(0,len(lis)):
    for j in range(0,len(lis)-i-1):
        if (lis[j] > lis[j+1]):
            [lis[j],lis[j+1]] = [lis[j+1],lis[j]]

print(lis)

# lis.sort()
# print(lis)