def welcome():
    print("Welcome to python")
welcome()

def name_print(name):
    print("Your name is: ", name)

name_print("ALIf")
name_print("Rahim")
name_print("Alam \n")

def greeting():
    return "Hello From Python Function"
message = greeting()
print(message, "\n")

# Write math using Function

def sum_function(num1, num2):
    return num1 + num2
print("Addition:", sum_function(2,3))
print("Addition:", sum_function(10,30), "\n")


def substract_function(num1, num2):
    return num1 - num2
print("Substraction:", substract_function(10,3), "\n")

# Lambda Function
lmdaMultification = lambda x,y : x*y
print("Multification By Lambda Function:", lmdaMultification(5,3))
