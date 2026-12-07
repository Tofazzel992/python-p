
total = 0
highest = -1
lowest = 101

highest_name = ""
lowest_name = ""

pass_count = 0
fail_count = 0
aplus_count = 0

students = input("how many students: ")

while not students.isdigit() or int(students) <= 0:
    print("give me right number of students")
    students = input("how many students: ")

students = int(students)

print("\n---------- Student Results ----------")
print(f"{'Name':<10} {'Marks':<8} {'Grade':<8} {'GPA':<5}")
print("-" * 35)

for i in range(students):

    print(f"\nstudent {i + 1}")
    name = input("name: ")

    marks = input("number: ")

    while not marks.isdigit() or int(marks) > 100:
        print("give me right number in 0 to 100")
        marks = input("give me the number again: ")

    marks = int(marks)

    if marks >= 80:
        grade = "A+"
        gpa = 5.00
        aplus_count += 1

    elif marks >= 70:
        grade = "A"
        gpa = 4.00

    elif marks >= 60:
        grade = "A-"
        gpa = 3.50

    elif marks >= 50:
        grade = "B"
        gpa = 3.00

    elif marks >= 40:
        grade = "C"
        gpa = 2.00

    elif marks >= 33:
        grade = "D"
        gpa = 1.00

    else:
        grade = "F"
        gpa = 0.00

    print(f"{name:<10} {marks:<8} {grade:<8} {gpa:<5.2f}")

    total += marks

    if marks >= 33:
        pass_count += 1
    else:
        fail_count += 1

    if marks > highest:
        highest = marks
        highest_name = name

    if marks < lowest:
        lowest = marks
        lowest_name = name

average = total / students

print("\n========== Final Report ==========")
print(f"Average Marks : {average:.2f}")
print(f"Highest Marks : {highest_name} ({highest})")
print(f"Lowest Marks  : {lowest_name} ({lowest})")
print(f"Passed        : {pass_count}")
print(f"Failed        : {fail_count}")
print(f"A+ Students   : {aplus_count}")
print("==================================")
