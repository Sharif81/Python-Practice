# String Data type
welcomeMessage: str = "Hello World!, Welcome to Python Language"
print(welcomeMessage)

#Now i want to sum two number in python: numeric Data Type

#int type date
a:int = 10; b:int = 50
print(f"Result is: {a} + {b} =", a + b)
print(type(a), "\n")

#float type data
d = 42.2
e = 43.5
print(f"Result is: {d} + {e} =", d + e)
print(type(d), "\n")

#complex type data
cc:complex = 450j
print(type(cc), "\n")

#String Type Data
name = "My name is ALif"
print(name)
print(type(name), "\n")

fristName = "Sharif"; middleName = "Ahmed"; lastName = "ALif"
print("My Name Is: ", fristName, middleName, lastName, "\n")

#Boolean Type Data
x = True
print(x)
print(type(x), "\n")

#Byte Data Type
numbers = [1,6,5,60,70,55]
print(numbers)
byteNumbers = bytearray(numbers)
byteNumbers[0] = 10
print(byteNumbers[0])
print(type(byteNumbers), "\n")

#Sequence Data Type (List, Tuple, Range)
#List
numbersList = [1,5,6,8,10,56]
print(numbersList)
print(type(numbersList), "\n")

#Tupul
numbersTuple = (5,10,63,88,96,45)
print(numbersTuple)
print(type(numbersTuple), "\n")

#Range
rangeList = range(9)
for r in rangeList: print(r)
print(type(rangeList), "\n")