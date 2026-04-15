import MyModule

MyModule.Greeting("Alif")

file = open("File.txt")
#print(file.read())


#file Open from Desktop
desktopFile = open("C:/Users/ALif/Downloads/test.txt")
#print(desktopFile.read(), "\n")


#file Open from Desktop Using With Keyword
#with open("C:/Users/ALif/Downloads/test.txt") as result:
       # print(result.read())

#file Write and Open from Desktop Using With Keyword

with open("C:/Users/ALif/Downloads/test.txt", "w") as result:
    result.write("Hello! This is Wirte to Python!")

with open("C:/Users/ALif/Downloads/test.txt") as result:
    print(result.read())
    result.close()


