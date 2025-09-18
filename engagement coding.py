# Step 1: Create a list of students (tuples -> ( name, age, grade))
students = [
    ("John", 17, 88),
    ("Alice", 16, 92),
    ("Bob", 17, 75),
    ("Diana", 16, 85)
    ]

# Step 2: Store the list inside a dictionary
classroom = {"students": students}

# Step 3: Perform the tasks

# Add a new student using append()
new_student = ("Ethan", 18, 90) 
classroom["students"]. append(new_student)

# Remove a student by name using remove()
for student in classroom["students"]:
    if student[0] == "Bob":
        classroom["students"].remove(student)
        break

# Find the highest grade among students
highest_grade = max(classroom["students"], key=lambda x: x[2])
print("Highest grade:", highest_grade) 

# Sort students by grade in descending order
classroom["students"].sort(key=lambda x: x[2], reverse=True) 

#Print the final classroom dictionary
print("\nFinal Classroom Dictionary:")
print(classroom)
