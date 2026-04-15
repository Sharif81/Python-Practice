tupleList = (1,2,5,6,)
print(tupleList)
print(type(tupleList))

#Convert Tuple to List
cnvrtList = list(tupleList)
cnvrtList[0] = 10
tupleList = tuple(cnvrtList)
print(tupleList,"\n")