# Name: Amber Gail C. Uy
# SA 4 - Class List With Attendance Checker
# Section: 9-Samat


from Doculan import Student
from Gamboa import ClassList
from datetime import datetime


# Create the class list
class_list = ClassList()


# 9-SAMAT class list
classmates = [
    Student(1, "Calix Kiel A.", "ABAD"),
    Student(2, "Peter Jharielle M.", "ANGELES"),
    Student(3, "Joaquin Ethan D.", "ARELLANO"),
    Student(4, "Keon P.", "CARRILLO"),
    Student(5, "Reginald Andrei D.", "FERRER"),
    Student(6, "Philip Excallibur P.", "FULLANTE"),
    Student(7, "Giovanni Roliz S.", "GAMBOA"),
    Student(8, "Aryann Theodore", "MILLO"),
    Student(9, "Franco Mateo SP.", "MOLINA"),
    Student(10, "Jacques Vincent Dion C.", "MONES"),
    Student(11, "Lyndon John F.", "NICOLAS"),
    Student(12, "John Oliver S.", "PADERNA"),
    Student(13, "Xian Gabriel D.", "PANGANIBAN"),
    Student(14, "King Berlin M.", "QUIAMBAO"),
    Student(15, "Yiel Craig R.", "REGENCIA"),
    Student(16, "Joshua Isiah D.", "TRIA"),
    Student(17, "Bien lliah Camyla", "ABLOLA"),
    Student(18, "Jamila Joelle M.", "ACOSTA"),
    Student(19, "Cai Li Avrencel V.", "BRAGAIS"),
    Student(20, "Denise Micalla P.", "DE DIOS"),
    Student(21, "Kayle B.", "DOCULAN"),
    Student(22, "Janine Chrisha M.", "DUCOS"),
    Student(23, "Coraenne Daemiel B.", "EVANGELISTA"),
    Student(24, "Jasmine Kaylee M.", "FALLA"),
    Student(25, "Marshall Clawd Andie A.", "MERGILLANO"),
    Student(26, "Kim Nicole B.", "PANGILINAN"),
    Student(27, "Chloe Gabrielle P.", "SADORRA"),
    Student(28, "Serena Beatriz C.", "SANCHEZ"),
    Student(29, "Rhian T.", "SANTOS"),
    Student(30, "Mathea A.", "SIBAL"),
    Student(31, "Amber Gail C.", "UY")
]


# Add all students to the collection
for student in classmates:
    class_list.add(student)


# Main program loop
while True:
    print("\n===== 9-SAMAT CLASS LIST & ATTENDANCE CHECKER =====")
    print("1. Add Student")
    print("2. Find Student")
    print("3. View All Students")
    print("4. Remove Student")
    print("5. Count Students")
    print("6. Mark Attendance")
    print("7. View Attendance")
    print("8. Exit")

    choice = input("\nEnter your choice: ").strip()

    # Add student
    if choice == "1":
        print("\n--- ADD STUDENT ---")

        try:
            class_number = int(input("Enter Class Number: "))
            first_name = input("Enter First Name: ").strip()
            last_name = input("Enter Last Name: ").strip()

            if class_number <= 0 or first_name == "" or last_name == "":
                print("Please enter valid student information.")
            else:
                student = Student(class_number, first_name, last_name)

                if class_list.add(student):
                    print("Student successfully added!")
                else:
                    print("Class number already exists!")

        except ValueError:
            print("Please enter a valid class number.")

    # Find student
    elif choice == "2":
        print("\n--- FIND STUDENT ---")

        try:
            class_number = int(input("Enter Class Number: "))
            student = class_list.getBy(class_number)

            if student is not None:
                print("\nStudent Found:")
                print(student)
            else:
                print("Student not found!")

        except ValueError:
            print("Please enter a valid class number.")

    # View all students
    elif choice == "3":
        print("\n--- 9-SAMAT CLASS LIST ---")

        students = class_list.getAll()

        if class_list.count() == 0:
            print("The class list is empty.")
        else:
            for student in students:
                print(student)

    # Remove student
    elif choice == "4":
        print("\n--- REMOVE STUDENT ---")

        try:
            class_number = int(input("Enter Class Number to remove: "))

            if class_list.removeBy(class_number):
                print("Student successfully removed!")
            else:
                print("Student not found!")

        except ValueError:
            print("Please enter a valid class number.")

    # Count students
    elif choice == "5":
        print("\n--- STUDENT COUNT ---")
        print("Total Students:", class_list.count())

    # Mark attendance
    elif choice == "6":
        print("\n--- MARK ATTENDANCE ---")

        try:
            class_number = int(input("Enter Class Number: "))
            student = class_list.getBy(class_number)

            if student is not None:
                date = input("Enter Date (YYYY-MM-DD): ").strip()

                try:
                    datetime.strptime(date, "%Y-%m-%d")

                except ValueError:
                    print("Invalid date! Please use YYYY-MM-DD.")

                else:
                    print("\nAttendance Status")
                    print("1. Present")
                    print("2. Absent")
                    print("3. Excused")
                    print("4. Unexcused")
                    print("5. Cutting")
                    print("6. Late")

                    status_choice = input("Choose status: ").strip()

                    statuses = {
                        "1": "Present",
                        "2": "Absent",
                        "3": "Excused",
                        "4": "Unexcused",
                        "5": "Cutting",
                        "6": "Late"
                    }

                    if status_choice in statuses:
                        student.markAttendance(date, statuses[status_choice])
                        print("Attendance successfully recorded!")
                        print("Total Days Present:", student.total_attendance_days)
                    else:
                        print("Invalid attendance status.")

            else:
                print("Student not found.")

        except ValueError:
            print("Please enter a valid class number.")

    # View attendance
    elif choice == "7":
        print("\n--- VIEW ATTENDANCE ---")

        try:
            class_number = int(input("Enter Class Number: "))
            student = class_list.getBy(class_number)

            if student is not None:
                date = input("Enter Date (YYYY-MM-DD): ").strip()

                try:
                    datetime.strptime(date, "%Y-%m-%d")

                except ValueError:
                    print("Invalid date! Please use YYYY-MM-DD.")

                else:
                    print("Student:", student)
                    print("Date:", date)
                    print("Attendance:", student.getAttendance(date))
                    print("Total Days Present:", student.total_attendance_days)

            else:
                print("Student not found.")

        except ValueError:
            print("Please enter a valid class number.")

    # Exit
    elif choice == "8":
        print("\nThank you for using the 9-SAMAT Class List & Attendance Checker!")
        break

    # Invalid choice
    else:
        print("Invalid choice. Please try again.")
