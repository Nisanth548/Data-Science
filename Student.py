def get_student_list(total_students):
    return range(1, total_students + 1);

def get_attendance(students_list):
    attendance = []
    print("Enter the roll numbers of students present (enter 0 to stop):")
    while len(attendance) <= len(students_list):
        roll_number = int(input())
        if roll_number in students_list:
            attendance.append(roll_number)
        elif roll_number == 0:
            break;
        else:
            print("Invalid roll number. Please enter a valid roll number from the student list.")
    return attendance

def get_duplicate_entries(attendance):
    duplicates = set()
    seen = set()
    for roll_number in attendance:
        if roll_number in seen:
            duplicates.add(roll_number)
        else:
            seen.add(roll_number)
    return seen, duplicates

def get_absent_students(students_list, seen):
    absent_students = []
    for roll_number in students_list:
        if roll_number not in seen:
            absent_students.append(roll_number)
    return absent_students

def class_percentage(attendance, total_classes):
    percentage = (len(attendance) / total_classes) * 100
    return percentage


def search_student(student_list, attendance, target):
    if target in student_list:
        if target in attendance:
            return "Student is Present"
        else:
            return "Student is Absent"
    else:
        return "Student not found in the class list"

class_name = input("Enter the class name:")
total_students = int(input("Enter the total number of students:"))
students_list = get_student_list(total_students)
attendance = get_attendance(students_list)
seen, duplicates = get_duplicate_entries(attendance)
absent_students = get_absent_students(students_list, seen)

print("Class Name:", class_name)
print("Total Students:", total_students)
print("Attendance:", attendance)
print("Duplicate Entries:", duplicates)
print("Unique Attendance:", seen)
print("Absent Students:", absent_students)
print("Class Percentage:", class_percentage(seen, total_students), "%")
print("Search student:", search_student(students_list, seen, int(input("Enter the roll number to search:"))))