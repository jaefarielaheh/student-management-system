from student_manager import StudentManager

manager = StudentManager()


while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")

    print("1. Add Student")
    print("2. Show All Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Update Student")
    print("6. Calculate Average")
    print("7. Exit")

    choice = input("Choose an option: ")

    # Add Student
    if choice == "1":

        name = input("Enter student name: ").strip()
        student_id = input("Enter student ID: ").strip()

        try:
            grade = float(input("Enter student grade: "))

            if not name or not student_id:
                print("Name and ID cannot be empty!")

            elif not 0 <= grade <= 20:
                print("Grade must be between 0 and 20!")

            elif manager.add_student(name, student_id, grade):
                print("Student added successfully!")

            else:
                print("Student ID already exists!")

        except ValueError:
            print("Please enter a valid grade!")

    # Show All Students
    elif choice == "2":

        students = manager.get_all_students()

        if not students:
            print("No students found!")

        else:
            for student in students:
                student.display_info()

    # Search Student
    elif choice == "3":

        student_id = input("Enter student ID: ").strip()

        student = manager.get_student(student_id)

        if student:
            student.display_info()

        else:
            print("Student not found!")

    # Delete Student
    elif choice == "4":

        student_id = input("Enter student ID: ").strip()

        if manager.delete_student(student_id):
            print("Student deleted successfully!")

        else:
            print("Student not found!")

    # Update Student
    elif choice == "5":

        student_id = input("Enter student ID: ").strip()

        student = manager.get_student(student_id)

        if student is None:
            print("Student not found!")

        else:
            name = input("Enter new name: ").strip()

            try:
                grade = float(input("Enter new grade: "))

                if not name:
                    print("Name cannot be empty!")

                elif not 0 <= grade <= 20:
                    print("Grade must be between 0 and 20!")

                elif manager.update_student(student_id, name, grade):
                    print("Student updated successfully!")

            except ValueError:
                print("Please enter a valid grade!")

    # Calculate Average
    elif choice == "6":

        average = manager.calculate_average()

        if average is None:
            print("No students available!")

        else:
            print("Students Average:", round(average, 2))

    # Exit
    elif choice == "7":

        print("Goodbye!")
        break

    else:
        print("Invalid option! Please try again.")