# Let's build a complete python project to demonstrate 
# and practice Lists, Tuples, and Sets using real-world examples. 
# Python Data Structures Management System
# 1. Project overview
# Build a student management system that allows users to:
# Add and remove students. 
# Store student information in lists. 
# Store fixed student records in tuples. 
# Use sets to prevent duplicate student IDs and course registrations. 
# Search for students. 
# Compare course registrations. 
# Display reports.
# 2. Project structure
# python-data-structures/
# |
# |-- main.py
# |-- students.py
# |-- courses.py
# |-- reports.py
# |-- README.md
# L___ requirements.txt
# 3. Data structures used
# Structure
# Purpose
# Example
# List
# Store student records
# students = []
# Tuple
# Store fixed information
# student = ("John", 20)
# Set
# Store unique student IDs
# student_ids = set()
# 4. Build the project

# from students import add_student, display_students
# from students import remove_student
# from courses import register_course, display_courses

students = []
student_ids = set()
courses = set()

# from students import add_student, display_students
# from students import remove_student
# from courses import register_course, display_courses

students = []
student_ids = set()
courses = set()

def menu():
    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add student")
        print("2. Display students")
        print("3. Remove student")
        print("4. Register course")
        print("4. Register course")
        print("5. Display courses")
        print("6. Exit")

        choice = input("Choose an option: ")
        if choice == "1":
             add_student(students, student_ids)
        elif choice == "2":
             display_students(students)
        elif choice == "3":
            remove_student(students, student_ids)
        elif choice == "4":
            register_course(courses)

        elif choice == "5":
            display_course(courses)

        elif choice == "6":
            print("Goodbye!")
            else:
            print("Invalid option. Try again.")

if _name_ == "_main_":
    menu()
# Create students.py:
def add_student(students, student_ids):
    student_id = input("Student ID: ")
    if student_id in student_ids:
        print("Student ID already exists!")
        return
    name = input("Student name: ")
    age = int(input("Student age: "))
# Tuple: fixed student information
    student = (student_id, name, age)

    # List: stores student records
    student.append(student)
