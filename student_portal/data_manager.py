import json

file_name = "students.json"  # File to store student data

# ---------------- Functions ---------------- #

# Function to add a student (checks duplicates)
def add_student(name, roll_no, department, email):
    student = {
        "name": name,
        "roll_no": roll_no,
        "department": department,
        "email": email
    }

    # Try to open file and read old data
    try:
        with open(file_name, "r") as f:
            data = json.load(f)
    except:
        data = []  # If file not found, start empty

    # Check if roll number already exists
    for s in data:
        if s["roll_no"] == roll_no:
            print(f"❌ Student with roll {roll_no} already exists!")
            return

    data.append(student)  # Add new student

    # Save all data back into file
    with open(file_name, "w") as f:
        json.dump(data, f, indent=4)

    print("✅ Student added successfully!")


# Function to show all students
def show_students():
    try:
        with open(file_name, "r") as f:
            data = json.load(f)
            print("\n--- All Students ---")
            for s in data:
                print(s)
    except:
        print("No students found yet.")


# Function to search a student by roll number
def search_student(roll_no):
    try:
        with open(file_name, "r") as f:
            data = json.load(f)
            for student in data:
                if student["roll_no"] == roll_no:
                    print("✅ Student found:", student)
                    return
            print("❌ Student not found.")
    except:
        print("No student data file found yet.")


# ---------------- Student Class ---------------- #
class Student:
    def __init__(self, name, roll_no, department, email):
        self.name = name
        self.roll_no = roll_no
        self.department = department
        self.email = email

    # Method to display info
    def display_info(self):
        print(f"Name: {self.name}, Roll No: {self.roll_no}, Department: {self.department}, Email: {self.email}")

    # Method to update email
    def update_email(self, new_email):
        self.email = new_email
        print(f"✅ Email updated to: {self.email}")


# ---------------- Try it ---------------- #
# Using functions
add_student("Muhammad Madni", "B23F0309SE065", "Software Engineering", "madni@example.com")
add_student("Ali Khan", "S101", "Computer Science", "ali@example.com")

show_students()
search_student("B23F0309SE065")
search_student("S999")

# Using class
student1 = Student("Sara Ahmed", "S102", "Electrical Engineering", "sara@example.com")
student2 = Student("Ahmed Ali", "S103", "Mechanical", "ahmed@example.com")

student1.display_info()
student2.display_info()

# Update email example
student1.update_email("sara.ahmed@uni.edu")
student1.display_info()
