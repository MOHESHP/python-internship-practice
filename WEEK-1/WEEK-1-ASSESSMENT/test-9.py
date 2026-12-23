class Person:
    def __init__(self, name):
        self.name = name


class Student(Person):
    def __init__(self, name, roll_number):
        super().__init__(name)   # call the parent constructor
        self.roll_number = roll_number


# Create a Student object
student1 = Student("Mohesh", 101)

# Print both attributes
print("Name:", student1.name)
print("Roll Number:", student1.roll_number)