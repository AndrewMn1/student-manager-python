def student_register(students):
    name = input("Student Name: ")

    #avoid duplicate names
    for student in students:
        if student["name"] == name:
            print("Student with that name already exists.")
            return

    grade1 = float(input("Grade 1: "))
    grade2 = float(input("Grade 2: "))
    grade3 = float(input("Grade 3: "))

    average = (grade1 + grade2 + grade3) / 3

    students.append({
        "name": name,
        "average": average
    })

    print("Student registered successfully.")

def list_students(students):

    for student in students:
        print(student)

def search_student(students, name):

    for student in students:
        if student["name"] == name:
            print(student["name"],  student["average"])
            break

        else:
            print("Student not found.")

def approve_student(students):

    for student in students:
        if student["average"] >= 7:
            print(student["name"], student["average"])