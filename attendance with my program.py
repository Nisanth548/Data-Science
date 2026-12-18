count=int(input("Enter the class strength:"))
attendance=[]



for y in range(count):
    attendance.append(int(input("enter the rollno")))
   # print(y)
#print(range(count))
   
print(attendance)
x=int(input("Enter the enquiry rollnumber:"))
print(x)

found=False

for roll_number in attendance:
    print(roll_number, x)
    if roll_number == x:
        found=True
        break
    

if found:
    print("Student is Present")
else:
    print("Student is Absent")
