from model.person import Person

class Staff(Person):
    def __init__(self, pid, name, age, staffID):
        super().__init__(pid, name, age)
        self.staffID = staffID

    def __str__(self):
        return f"StaffId: {self.staffID}. Name: {self.name}. Age: {self.age}"
