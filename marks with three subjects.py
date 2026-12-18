count = int(input("Enter the number of subjects:"))
total_marks = 0
result = "pass"

for y in range(count):
    subject_name = input(f"Enter the name of subject {y + 1}:")
    mark = int(input(f"Enter the {subject_name} mark:"))
    while mark < 0 or mark > 100:
        print("Invalid mark entered. Please enter a mark between 0 and 100.")
        mark = int(input(f"Enter the {subject_name} mark:"))
    if mark < 50:
        result = "fail"
    total_marks += mark # total_marks = total_marks + mark

average_marks = total_marks / count

print("Total marks:", total_marks)
print("Average marks:", average_marks)
print("Result:", result)