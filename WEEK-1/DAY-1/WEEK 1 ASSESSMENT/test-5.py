class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_details(self):
        print("Student Name:", self.name)
        print("Student Age:", self.age)


# Create an object
student1 = Student("Mohesh", 19)

# Display the details
student1.display_details()