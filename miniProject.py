##store student data

students = [
    {"name": "Rahul", "marks" : 85},
    {"name": "Priya", "marks": 92},
    {"name": "Amit", "marks": 35},
    {"name": "Sneha", "marks": 88},
    {"name": "Riya", "marks": 95}

]
print(students)

## display students

print("\n===== ALL STUDENTS =====")
def display_students(students):
    for student in students:
        print(student["name"], student["marks"])

display_students(students)

## top scorer

print("\n===== TOP SCORER =====")
def find_topper(students):
    topper = students[0]

    for student in students:
        if student["marks"] > topper["marks"]:
            topper = student
    return topper

topper = find_topper(students)

print("Topper:", topper["name"])
print("marks:", topper["marks"])

## filter students above  80

print("\n===== STUDENTS ABOVE 80 =====")
print("students scoring above 80:")

def filter_students(students, minimum_marks):
    for student in students:
        if student["marks"] > minimum_marks:
            print(student["name"], student["marks"])

filter_students(students, 80)

## sort student by marks

print("\n===== SORTED BY MARKS =====")

def sort_students(students):
    return sorted(
        students,
        key=lambda student: student["marks"],
        reverse=True
    )

students_sorted = sort_students(students)

for student in students_sorted:
    print(student["name"], student["marks"])

## AVG  marks

print("\n===== AVERAGE MARKS =====")
def calculate_average(students):
    total = 0

    for student in students:
        total += student["marks"]

    return total / len(students)

average = calculate_average(students)

print("Average Marks:", average)


## Pass/ Fail analysis

print("\n===== PASS / FAIL =====")
def check_pass_fail(students):
    for student in students:
        if student["marks"] >= 40:
            print(student["name"], "pass")
        else:
            print(student["name"], "Fail")
check_pass_fail(students)

## Grade calculate

print("\n ===== GRADE =====")

def grade_cal(students):
    for student in students:
        if student["marks"] >= 90:
            print(student["name"], "A")
        elif student["marks"] >=70:
            print(student["name"], "B")
        elif student["marks"] >= 50:
            print(student["name"], "C")
        elif student["marks"] >= 30:
            print(student["name"], "D")
        else:
            print(student["name"], "F")

grade_cal(students)

## count grade
print("\n ===== GRADE COUNT =====")

def count_grades(students):
    grade_count = {
        "A": 0,
        "B": 0,
        "C": 0,
        "D": 0,
        "F": 0
    }

    for student in students:
        marks = student["marks"]

        if marks >= 90:
            grade_count["A"] += 1
        elif marks >= 70:
            grade_count["B"] += 1
        elif marks >= 50:
            grade_count["C"] += 1
        elif marks >= 30:
            grade_count["D"] += 1
        else:
            grade_count["F"] += 1

    return grade_count

result = count_grades(students)

for grade, count in result.items():
    print(grade, "→", count)

## search student

print("\n ===== STUDENT SEARCH =====")
def search_student(students, name):
    for student in students:
        if student["name"].lower() == name.lower():
            return student
    return None

def get_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 50:
        return "C"
    elif marks >= 30:
        return "D"
    else:
        return "F"

name = input("Enter student name: ")

result = search_student(students, name)

if result:
    print("Name", result["name"])
    print("Marks", result["marks"])
    print("Grade", get_grade(result["marks"]))
else:
    print("Student not found")
