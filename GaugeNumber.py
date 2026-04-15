import random

randomNumber = random.randrange(1,100)
print(randomNumber)
userInput = int(input("Please Guess the number: "))
print(randomNumber)
if userInput > randomNumber:
    print("The number is High")
elif userInput < randomNumber:
    print("The number is Low")
else :
    print("The number match")