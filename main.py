<<<<<<< HEAD
def main():
    print("Hello from oop682!")


if __name__ == "__main__":
    main()
=======
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def inf(self):
        print(f"{self.name} is {self.age} years old")

    def __str__(self):
        return(f"{self.name} is {self.age} years")

def main():
    my_dog = Dog("Buddy", 3)
    your_dog = Dog("Paulis", 5)
    print(my_dog)

if __name__ == "__main__":
    main()
>>>>>>> 2227e0fb46e80fa939baaa14288c4de06504e2dc
