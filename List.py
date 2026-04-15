#List Data
from operator import index

listData = [11,50,60,88,90]
print(type(listData))
print(listData)

#Access List Items
print(listData[1])

#Change List Items
listData[0] = 100
print(listData)

#Add List Items
listData.append(150)
print(listData)

#Remove List Items
listData.pop(3)
print(listData, "\n")

#Loop Lists
for item in listData:
    print(item)

#List Comprehension
listComprehension = [5,4,11,3,2,8,9]
print(listComprehension)
comprehensionResult = [res **2 for res in listComprehension]
print(comprehensionResult)

#Sort Lists
listComprehension.sort()
print(listComprehension)

#Copy List
copyList = listComprehension.copy()
print(copyList, "\n")


#Join List
listA = [1,2,3,4,5]
listB = ['a','b','c','d','e']

for item in listB:
    listA.append(item)

print(listA,"\n")
