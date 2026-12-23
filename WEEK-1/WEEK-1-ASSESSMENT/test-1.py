# Get the student's name
name = input("Enter student name: ")

# Get three marks and convert them to integers
mark1 = int(input("Enter mark for subject 1: "))
mark2 = int(input("Enter mark for subject 2: "))
mark3 = int(input("Enter mark for subject 3: "))

# Calculate total and average
total = mark1 + mark2 + mark3
average = total / 3

# Display the results
print("\n--- Result ---")
print("Name:", name)
print("Total:", total)
print(f"Average: {average:.2f}") 