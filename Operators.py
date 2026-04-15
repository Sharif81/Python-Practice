#Arithmetic Operators
a = 50; b = 5
print("Addition: ", a + b)
print("Subtraction: ", a - b)
print("Multiplication: ", a * b)
print("Division: ", a / b)
print("Floor Division: ", a // b)
print("Modulus: ", a % b)
print("Exponentiation: ", a ** b, "\n")

#Assignment Operators
b = 50
b += 10
#b = b + 10
print(b)

#Comparison Operators
x = 50; y = 60
print(f"Equal: {x} == {y}: ", x == y)
print(f"Not Equal: {x} != {y}: ", x != y)

#Logical Operators
print(f"Logical And Operator: {x} > 10 And {x} < 100 = ", (x > 10 and x < 100), "\n")

#Swapping
c = 50; d = 60
print(f"Before Swapping: c = {c}, d = {d} ")

c,d = d,c
print(f"After Swapping: c = {c}, d = {d} ")

#Sum
num1 = input("Enter a number: ")
num2 = input("Enter another number: ")
sum = int(num1) + int(num2)
print("Result: ",sum)