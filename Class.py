class UserInfo:
    name = ""
    age = 0

u = UserInfo()
u.name = "alif"; u.age = 25
print(f"Name: {u.name}, Age: {u.age}")


# Class using function

class StudentInfo:
    def __init__(self, student_id, name, age):
        self.student_id = student_id
        self.name = name
        self.age = age

alif = StudentInfo(1, "ALif", 29)
atif = StudentInfo(2, "Atif", 55)
nayan = StudentInfo(3, "nayan", 22)

students = [atif, alif, nayan]
for s in students:
    print(f"Student Info: Student_ID: {s.student_id}, Name: {s.name}, Age: {s.age}", )