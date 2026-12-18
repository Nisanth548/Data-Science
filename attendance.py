attendance = [101, 102, 104, 105, 108]
target = 105
for roll_number in attendance:
    if roll_number == target:
        print("Student is Present")
        break
    else:
        print("Student is Absent")
        break
