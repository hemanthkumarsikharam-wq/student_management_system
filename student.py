
from student_management.storage import load_students, save_students

from student_management.validation import (
    validate_name,
    validate_roll_no,
    validate_age,
    validate_marks
)


class StudentManager:

    def __init__(self):
        self.students = load_students()

    # Add Student
    def add_student(self):
        try:
            roll_no = input("Enter Roll Number: ")
            validate_roll_no(roll_no)

            if any(s["roll_no"] == int(roll_no)
                   for s in self.students):
                print("Roll number already exists!")
                return

            name = input("Enter Student Name: ")
            validate_name(name)

            age = input("Enter Age: ")
            validate_age(age)

            marks = input("Enter Marks: ")
            validate_marks(marks)

            student = {
                "roll_no": int(roll_no),
                "name": name,
                "age": int(age),
                "marks": float(marks)
            }

            self.students.append(student)
            save_students(self.students)

            print("Student added successfully!")

        except ValueError as e:
            print("Error:", e)

    # View Student
    def view_student(self):
        roll_no = input("Enter Roll Number to view: ")

        try:
            validate_roll_no(roll_no)
            roll_no = int(roll_no)

            for student in self.students:
                if student["roll_no"] == roll_no:
                    print("Student Found!")
                    print(student)
                    return

            print("Student not found!")

        except ValueError as e:
            print("Error:", e)

    # View Students
    def view_students(self):
        if not self.students:
            print("No student records found!")
            return

        for student in self.students:
            print("\n----------------------")
            print("Roll Number:", student["roll_no"])
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Marks:", student["marks"])

    # Search Student
    def search_student(self):
        roll_no = input("Enter Roll Number to search: ")

        try:
            validate_roll_no(roll_no)
            roll_no = int(roll_no)

            for student in self.students:
                if student["roll_no"] == roll_no:
                    print("Student Found!")
                    print(student)
                    return

            print("Student not found!")

        except ValueError as e:
            print("Error:", e)

    # Update Student
    def update_student(self):
        roll_no = input("Enter Roll Number to update: ")

        try:
            validate_roll_no(roll_no)
            roll_no = int(roll_no)

            for student in self.students:
                if student["roll_no"] == roll_no:

                    name = input("Enter New Name: ")
                    validate_name(name)

                    age = input("Enter New Age: ")
                    validate_age(age)

                    marks = input("Enter New Marks: ")
                    validate_marks(marks)

                    student["name"] = name
                    student["age"] = int(age)
                    student["marks"] = float(marks)

                    save_students(self.students)

                    print("Student updated successfully!")
                    return

            print("Student not found!")

        except ValueError as e:
            print("Error:", e)

    # Delete Student
    def delete_student(self):
        roll_no = input("Enter Roll Number to delete: ")

        try:
            validate_roll_no(roll_no)
            roll_no = int(roll_no)

            for student in self.students:
                if student["roll_no"] == roll_no:

                    self.students.remove(student)
                    save_students(self.students)

                    print("Student deleted successfully!")
                    return

            print("Student not found!")

        except ValueError as e:
            print("Error:", e)
