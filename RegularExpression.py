import re

text = "Hello World"
result = re.findall("^Hello", text)

if result:
    print("Yes, The String Start with Hello")
else:
    print("No Match")    