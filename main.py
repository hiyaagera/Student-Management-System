students=[]
def add_student():
       marks=[]
       name=input("Enter name of the student ")
       roll_no=input("Enter Roll No. ")
       for student in students:
            if student["roll_no"] == roll_no:
                print("This roll number already exists!")
                return
       for i in range(1, 4):
            while True:
                try:
                    mark = int(input(f"Enter marks for subject {i}: "))

                    if mark < 0 or mark > 100:
                        print("Invalid marks! Enter marks between 0 and 100.")
                    else:
                        marks.append(mark)
                        break
            
                except ValueError:
                     print("Please enter a valid number.")
       student = {
                    "name": name,
                    "roll_no": roll_no,
                    "marks": marks
                }
       students.append(student)
       with open("students.txt", "a") as file:
            file.write(f"{name},{roll_no},{marks[0]},{marks[1]},{marks[2]}\n")
       print("The name is ",name)
       print("Roll No.: ",roll_no)
       print("The marks are: ",marks)


       
def search_student():
    search_roll = input("Enter the roll number to search: ")

    found = False

    for student in students:
        if student["roll_no"] == search_roll:
            print("\nStudent Found!")
            print("Name:", student["name"])
            print("Roll No.:", student["roll_no"])
            print("Marks:", student["marks"])
            found = True
            break

    if not found:
        print("Student not found.")

def calculate_average():
    if not students:
        print("No student records found.")
    else:
        print("\nStudent Average Marks")

        for student in students:
            marks = student["marks"]
            average = sum(marks) / len(marks)

            print("\nName:", student["name"])
            print("Roll No.:", student["roll_no"])
            print("Average Marks:", round(average, 2))

def load_students():
    try:
        with open("students.txt", "r") as file:
            for line in file:
                try:
                    data = line.strip().split(",")

                    if len(data) != 5:
                        continue

                    marks = [
                        int(data[2]),
                        int(data[3]),
                        int(data[4])
                    ]

                    if any(mark < 0 or mark > 100 for mark in marks):
                        continue

                    student = {
                        "name": data[0],
                        "roll_no": data[1],
                        "marks": marks
                    }

                    students.append(student)

                except ValueError:
                    print("Skipping an invalid student record.")

    except FileNotFoundError:
        pass

load_students()

choice=0
while choice!=5:
    print("Welcome to Student Management System\n")
    print("""
             1. Add Student
             2. View All Students
             3. Search Student
             4. Calculate Average Marks
             5. Exit""")
    while True:
        try:
            choice = int(input("Enter your choice: "))
            break
        except ValueError:
            print("Please enter a valid number.")
    if choice == 1:
    # Add student
        add_student()

    elif choice == 2:
        if not students:
            print("No student records found.\n")

        else:
            print("All Student Records")

            for student in students:
                print("\nName:", student["name"])
                print("Roll No.:", student["roll_no"])
                print("Marks:", student["marks"])
            

    elif choice == 3:
        search_student()

    elif choice == 4:
        calculate_average()

    elif choice == 5:
    # Exit
        print("Thank you for using Student Management System!")

    else:
        print("Invalid choice")


