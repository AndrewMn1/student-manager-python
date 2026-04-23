from database.data import load_students, save_students
from operations import *

def main():
    students = load_students()

    while True:

        print("\n====== STUDENT MANAGER ======\n1- Register\n2- List students\n3- Search\n4- Approved\n5- Exit")

        option = input("What would you like to do?")

        if option == "1":
            student_register(students)
            save_students(students)

        elif option == "2":
            list_students(students)

        elif option == "3":
            name = input("Student name: ")

            search_student(students,name)

        elif option == "4":
            print("\n====== APPROVED ======\n")
            approve_student(students)

        elif option == "5":
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()