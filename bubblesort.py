numbers=[3,5,2,78,54,99,89,78]
print("Original list:",numbers)
n = len(numbers)
print("length of the list:", n)
print("range:", list(range(n)))
for i in range(n-1):
    print("i:",i, n-i-1)
    for j in range(0,n-i-1):
        if numbers[j]>numbers[j+1]:
            temp = numbers[j]
            numbers[j] = numbers[j+1]
            numbers[j+1]= temp # For above three lines: numbers[j], numbers[j+1] = numbers[j+1], numbers[j]
print("Sorted list:",numbers)