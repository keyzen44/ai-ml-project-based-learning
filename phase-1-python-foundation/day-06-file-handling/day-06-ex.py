import csv
import json
import os
 
current_folder= os.path.join(os.path.dirname(__file__))
my_profile = os.path.join(current_folder,"my_profile.txt")
new_profile = os.path.join(current_folder,"new_profile.txt")


#-------------------------------------
# EXERCISE-1 - write a text file
#-------------------------------------

with open(my_profile,"w") as file:
    file.write("Name : Your Name\n")
    file.write("Course:python Programming\n")
    file.write("Learning goal: Bacome a pyhton developer\n")

#-------------------------------------
# EXERCISE-2 - read a text file
#-------------------------------------
print("\n Contents of my_profile.txt:")
with open(my_profile,"r") as file:
    print(file.read())

#-------------------------------------
#Exercise-3 - Append content
#-------------------------------------
with open(new_profile,"a") as file:
    file.write("Current Topic: Python File Handling\n")
print("\nNew line appended successfully:")
print("\n Updated file contents:")
with open(new_profile,"r") as file:
    print(file.read())


#------------------------------
#Exercise 4 - CSV practice
#------------------------------
students = [ 
    ["Name","Marks"],
    ["Alice",85],
    ["John",90],
    ["David",75],
    ["Sarah",85],
    ["Emma",95]
]
with open("students.csv","w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(students)
#Read csv file and calculate average marks 
total= 0
count = 0
with open("students.csv","r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        total += int(row["Marks"])
        count +=1
average = total / count
print("\n Average marks of students:", average)

#-------------------------
#Exercise 5 - JSON practice
#-------------------------
#create a dictionary
student = {
    "name":"alice",
    "course":" python programming",
    "skills":["python","Problem Solving","Data Analysis"]
}
#save dictionary to a json file
with open("student.json","w") as file:
    json.dump(student,file,indent=4)
#Read json file 
with open("student.json","r") as file:
    data= json.load(file)
print("Data from json file:")
print(data)

#-------------------------------------
#Exercise 6 - Exception Handling
#-------------------------------------
try:
    num1 = float(input("Enter the first number:"))
    num2 = float(input("Enter the second number:"))
    result= num1/num2
    print("Rseult :",result)
except ValueError:
    print("Error: Please enter valid numeric values.")
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
except Exception as e:
    print("Unexpected error:",e)

