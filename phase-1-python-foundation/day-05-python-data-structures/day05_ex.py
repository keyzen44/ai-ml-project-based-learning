# Exercise 1 -list operations
 #Create a list of five subjects
subjects =[ "maths","english","history","computer science","science"]
#Displaying present string
print(subjects)
#ADD one subject
subjects.append("LAW")
#REMOVE one subject
subjects.remove("maths")
print(subjects)
subjects.remove(subjects[2])
#Print the final list
print(subjects)


# Exercise 2- Tuple access
#Create a tuple containing name,age and course
student = ("Alice",20,"computer science")
#print each value separately
print("NAME:",student[0])
print("AGE:", student[1])
print("Course:", student[2])
#Print using loop
for item in student:
    print(item)

#Exercise 3-Remove duplicates
#Create a list with duplicate numbers
numbers = [10, 20, 10, 30, 20, 40, 30] 
#Convert the list into a set
unique_number = set(numbers)
#Print the unique numbers
print(unique_number)
 
#Exercise 4-Dictionary update
#Create the dictionary
student ={
    "Name": "alice",
    "Age":20,
    "Course": "BCOM",
    "Marks": 85
}
#updae marks
student["Marks"]= 90
#add new key
student["college"] = "ABC universtiy"
print(student)

#Exercise 5-Student records-loop display
students = {
    "ALICE": 85,
    "John" : 90,
    "david": 75,
    "sarah": 85
}
#using loop to display student records.
for name, marks in students.items():
    print("Name:",name,"| Marks:",marks)
    average = sum(students.values())/len(students)
    print("Average marks of students:",average)

#Exercise 6-Common students
python_students = { "Alice","John","David"}
sql_students = {"John","Sarah","David"}
#1.Students enrolled in the both courses
both_courses = python_students &sql_students
#2.students enrolled only in python course
only_python= python_students - sql_students
#3. All unique students
all_students = python_students | sql_students
print("Both courses:",both_courses)
print("Only python course:",only_python)
print("All unique students:",all_students)
print("All unique students:",all_students)

