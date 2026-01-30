#Inheritance (การสืบทอด)
#การสร้างคลาสใหม่จากคลาสที่มีอยู่เดิมเพื่อนำโค้ดกลับมาใช้ใหม่ (ความสัมพันธ์แบบ "Is-A")
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Student(Person):
    def __init__(self, name, age, studentID):
        super().__init__(name, age)
        self.studentID = studentID

class Staff(Person):
    def __init__(self, name, age, staffID):
        super().__init__(name, age)
        self.staffID = staffID

def main():
    student1 = Student("Buddy", 20, "S12345")
    staff1 = Staff("Paulis", 45, "T98765")
    
    print(f"Student: {student1.name}, ID: {student1.studentID}")
    print(f"Staff: {staff1.name}, ID: {staff1.staffID}")


def get_person_info(person):
    print(isinstance(person, Person))
    return f"name: {person.name}, Age: {person.age}"

get_person_info(Student)
get_person_info(Staff)

