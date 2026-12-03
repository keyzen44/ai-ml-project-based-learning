#STUDENT RECORD MANAGER
import os
import csv

FILE_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "students.csv")

#LOAD RECORDS FROM CSV
def load_students():
    students =[]

    if not os.path.exists(FILE_NAME):
        return students

    try:
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                students.append(row)

    except (OSError,ValueError,KeyError,csv.Error) as error:
        print("Could not load student records",error)

    return students

#save records to CSV
def save_students(students):
    try:
        with open(FILE_NAME, "w", newline="") as file:
            fieldnames = ["name", "course", "marks"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(students)
            print("Records saved successfully")
    except OSError as error:
        print("Could not save records:",error)

#Add a student record
def add_student(students):

    name = input("enter student Name:")
    course = input("Enter course:")

    if not name or not course:
        print("Name and Course cannot be empty")
        return
    
    try:
        marks = float(input("Enter marks(0-100):"))

        if not 0<= marks <=100:
            print("Marks must be between 0 and 100.")
            return
    except ValueError:
        print("Please enter a valid number")
        return

    student ={
        "name": name,
        "course" :course,
        "marks" : marks
    }

    students.append(student)
    save_students(students)

    print("Student record added successfully")

#display students
def display_students(students):
    if not students:
        print("No student records found.")
        return
    print("\n=====STUDENT RECORDS=====")
    for student in students:
        print( "NAME:",student["name"]," | COURSE",student["course"]," | MARKS",student["Marks"])


#Search for a student 
def search_student(students):
    name = input("Enter student name to search:").strip()

    found =False
    for student in students:
        if student["name"].lower() == name.lower():
            print("\nStudent found!")
            print("NAME:",student["name"]," | COURSE:",student["course"]," | MARKS:",student["Marks"])
            found = True

    if not found:
        print("Student not found.")

#Calculate average marks
def  calculate_average(students):
    if not students:
        print("No student available")
        return

    total = sum(student["Marks"] for student in students)
    average = total/len(students)

    print("Average marks of students:",round(average,2))

#Main program
def main():
    students = load_students()

    while True:
        print("\n=====STUDENT RECORD MANAGER=====")
        print("1. Add Student Record")
        print("2. Display Student Records")
        print("3. Search Student Record")
        print("4. Calculate Average Marks")
        print("5. Exit")

        choice = input("Enter your choice (1-5):")

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            calculate_average(students)
        elif choice == "5":
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__== "__main__":
    main()
