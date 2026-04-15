class Person:
    def __init__(self, fname, lname):
        self.fname = fname
        self.lname = lname

    def printPerson(self):
        print(self.fname, self.lname)

a = Person("Sharif Ahmed", "ALif")
a.printPerson()

class Student(Person):
    pass
s = Student("Tabassum","Khandaker")
s.printPerson()