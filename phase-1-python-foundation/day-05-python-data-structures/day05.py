# DAY 5 PROJECT: STUDENT RECORDS MANAGEMENT SYSTEM

students = [
    {"name":"Alice:", "marks":85},
    {"name": "John", "marks": 90},
    {"name": "David", "marks": 30},
    {"name": "Sarah", "marks": 95},
    {"name": "Michael", "marks": 65}
]

#FUNCTION 1: Display student records
def display_student(records):
    print("\n=====STUDENT RECORDS======")

    for student in records:
        print(
            "NAME:", student["name"],
            "| MARKS:", student["marks"]
            )


# FUNCTION 2: calculate average
def calculate_average(records):
    total = 0
    for student in records:
        total +=student["marks"]

    return total/len(records)

# FUCNTION 3: Find top student
def find_top_student(records):
    top_student= records[0]
    for student in records:
        if student["marks"] > top_student["marks"] :
            top_student=student

    return top_student

# FUCNTION 4: Count passed and failed students
def count_results(records):
    passed = 0
    failed =0

    for student in records:
        if student["marks"]>= 35:
            passed +=1
        else:
            failed +=1

    return passed,failed

# Generate report
if len(students)>0:
    display_student(students)

    average = calculate_average(students)
    top_student = find_top_student(students)
    passed, failed = count_results(students)

    print("\n===== PERFORMANCE REPORT =====")
    print("Total Students:", len(students))
    print("Average Marks:", round(average, 2))
    print("Top Student:", top_student["name"])
    print("Top Marks:", top_student["marks"])
    print("Passed:", passed)
    print("Failed:", failed)

else:
    print("No student records available.")




