import json

# Get details from the user
name = input("Enter student name: ")
age = int(input("Enter student age: "))

# Store them in a dictionary
student = {
    "name": name,
    "age": age
}

# Save the dictionary to a JSON file
with open("student.json", "w") as file:
    json.dump(student, file, indent=4)

print("\nStudent details saved successfully!\n")

# Read the data back from the file
with open("student.json", "r") as file:
    data = json.load(file)

# Display the saved information
print("Student Name:", data["name"])
print("Student Age:", data["age"])