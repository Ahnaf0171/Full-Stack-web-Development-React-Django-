import json

# Class Definitions
class Person:
    def __init__(self, name, age, address):
        self.name = name
        self.age = age
        self.address = address

    def display_person_info(self):
        print(f"Name: {self.name}, Age: {self.age}, Address: {self.address}")


class Student(Person):
    def __init__(self, name, age, address, student_id):
        super().__init__(name, age, address)
        self.student_id = student_id
        self.grades = {}
        self.courses = []

    def add_grade(self, subject, grade):
        if subject in self.courses:
            self.grades[subject] = grade
            print(f"Grade {grade} added for {self.name} in {subject}.")
        else:
            print(f"Cannot assign grade. {self.name} is not enrolled in {subject}.")

    def enroll_course(self, course):
        if course not in self.courses:
            self.courses.append(course)
            print(f"{self.name} enrolled in {course}.")
        else:
            print(f"{self.name} is already enrolled in {course}.")

    def display_student_info(self):
        self.display_person_info()
        print(f"Student ID: {self.student_id}")
        print(f"Enrolled Courses: {', '.join(self.courses)}")
        print(f"Grades: {self.grades}")


class Course:
    def __init__(self, course_name, course_code, instructor):
        self.course_name = course_name
        self.course_code = course_code
        self.instructor = instructor
        self.students = []

    def add_student(self, student):
        if student not in self.students:
            self.students.append(student)
            print(f"{student.name} (ID: {student.student_id}) enrolled in {self.course_name} (Code: {self.course_code}).")

    def display_course_info(self):
        print(f"Course Name: {self.course_name}, Code: {self.course_code}, Instructor: {self.instructor}")
        print("Enrolled Students:")
        for student in self.students:
            print(f"- {student.name} (ID: {student.student_id})")


# System Functions
students = {}
courses = {}

def add_student():
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    address = input("Enter Address: ")
    student_id = input("Enter Student ID: ")
    student = Student(name, age, address, student_id)
    students[student_id] = student
    print(f"Student {name} (ID: {student_id}) added successfully.")


def add_course():
    course_name = input("Enter Course Name: ")
    course_code = input("Enter Course Code: ")
    instructor = input("Enter Instructor Name: ")
    course = Course(course_name, course_code, instructor)
    courses[course_code] = course
    print(f"Course {course_name} (Code: {course_code}) created with instructor {instructor}.")


def enroll_student_in_course():
    student_id = input("Enter Student ID: ")
    course_code = input("Enter Course Code: ")
    if student_id in students and course_code in courses:
        student = students[student_id]
        course = courses[course_code]
        student.enroll_course(course.course_name)
        course.add_student(student)
    else:
        print("Invalid student ID or course code.")


def add_grade_for_student():
    student_id = input("Enter Student ID: ")
    course_code = input("Enter Course Code: ")
    grade = input("Enter Grade: ")
    if student_id in students and course_code in courses:
        student = students[student_id]
        if courses[course_code].course_name in student.courses:
            student.add_grade(courses[course_code].course_name, grade)
        else:
            print(f"Student {student_id} is not enrolled in {course_code}.")
    else:
        print("Invalid student ID or course code.")


def display_student_details():
    student_id = input("Enter Student ID: ")
    if student_id in students:
        students[student_id].display_student_info()
    else:
        print("Student not found.")


def display_course_details():
    course_code = input("Enter Course Code: ")
    if course_code in courses:
        courses[course_code].display_course_info()
    else:
        print("Course not found.")


# File Operations
def save_data():
    """
    Save all student and course data to a JSON file.
    """
    try:
        # Combine students and courses into a single dictionary
        data = {
            "students": {sid: {
                "name": student.name,
                "age": student.age,
                "address": student.address,
                "student_id": student.student_id,
                "grades": student.grades,
                "courses": student.courses
            } for sid, student in students.items()},
            "courses": {cid: {
                "course_name": course.course_name,
                "course_code": course.course_code,
                "instructor": course.instructor,
                "students": [s.student_id for s in course.students]
            } for cid, course in courses.items()}
        }

        # Write the data to JSON file
        with open("data.json", "w") as file:
            json.dump(data, file, indent=4)
        print("All student and course data saved successfully.")
    except Exception as e:
        print(f"Error while saving data: {e}")



def load_data():
    """
    Load all student and course data from a JSON file.
    """
    global students, courses
    try:
        with open("data.json", "r") as file:
            data = json.load(file)

        # Rebuild students
        students = {}
        for sid, info in data["students"].items():
            student = Student(
                name=info["name"],
                age=info["age"],
                address=info["address"],
                student_id=info["student_id"]
            )
            student.grades = info["grades"]
            student.courses = info["courses"]
            students[sid] = student

        # Rebuild courses
        courses = {}
        for cid, info in data["courses"].items():
            course = Course(
                course_name=info["course_name"],
                course_code=info["course_code"],
                instructor=info["instructor"]
            )
            course.students = [students[sid] for sid in info["students"]]
            courses[cid] = course

        print("Data loaded successfully.")
    except FileNotFoundError:
        print("No data file found. Starting with an empty system.")
    except Exception as e:
        print(f"Error while loading data: {e}")


# CLI Menu
def main_menu():
    while True:
        print("\n==== Student Management System ====")
        print("1. Add New Student")
        print("2. Add New Course")
        print("3. Enroll Student in Course")
        print("4. Add Grade for Student")
        print("5. Display Student Details")
        print("6. Display Course Details")
        print("7. Save Data to File")
        print("8. Load Data from File")
        print("0. Exit")

        option = input("Select Option: ")
        if option == "1":
            add_student()
        elif option == "2":
            add_course()
        elif option == "3":
            enroll_student_in_course()
        elif option == "4":
            add_grade_for_student()
        elif option == "5":
            display_student_details()
        elif option == "6":
            display_course_details()
        elif option == "7":
            save_data()
        elif option == "8":
            load_data()
        elif option == "0":
            print("Exiting Student Management System. Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main_menu()
