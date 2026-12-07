#DAY 7 project:STUDENT MANAGEMENT SYSTEM USING OOP

class Student:
    def __init__(self,name,course,marks):
        self.name = name
        self.course = course
        self.marks = marks

    def calculate_grade(self):
        if self.marks>=90:
            return "A+"
        elif self.marks>=75:
            return "A"
        elif self.marks>=50:
            return "B"
        elif self.marks>=35:
            return "C"
        else:
            return "F"

    def display_details(self):
        print("\nStudent Name:",self.name)
        print("Course:", self.course)
        print("Marks:", self.marks)
        print("Grade:", self.calculate_grade())

    def is_passed(self):
        return self.marks >=35

#create Student objects
student1= Student("Alice","BCA",85)
student2 = Student("John","BCA",90)
student3 = Student("David", "BCA", 30)
student4 = Student("Sarah", "BCA", 95)
student5 = Student("Michael", "BCA", 65)

#Store objects in a list
students= [
    student1,
    student2,
    student3,
    student4,
    student5
]
#Display all students
print("=============STUDENT RECORDS========")
for student in students:
    student.display_details()

#Calculate class average
total_marks =0
for student in students:
    total_marks+=student.marks
average = total_marks /len(students)

#Find top student
top_student = students[0]
for student in students:
    if student.marks > top_student.marks:
        top_student = student
#count passed and failed students
passed =0
failed=0
for student in students:
    if student.is_passed():
        passed +=1
    else:
        failed +=1

# Final report

print("\n===== CLASS PERFORMANCE REPORT =====")

print("Total Students:", len(students))
print("Average Marks:", round(average, 2))
print("Top Student:", top_student.name)
print("Top Marks:", top_student.marks)
print("Passed:", passed)
print("Failed:", failed)

print("====================================")




