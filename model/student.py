from model.person import Person

class Student(Person):
    def __init__(self, pid, name, age, studentID):
        super().__init__(pid, name, age)
        self.studentID = studentID

    def __str__(self):
        return f"Student ID: {self.studentID}. Name: {self.name}. Age: {self.age}"

# def main():
#     my_student = Student("Buddy", 20, "S99")
#     print(my_student)