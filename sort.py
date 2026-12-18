numbers=[12,5,8,20,3,8,8,3]
numbers.sort()
print("Sorted numbers:", numbers[-2])

un=set(numbers)
print("Unique numbers:", un)


x=20
if x in numbers:
    print("x is found.")
else:
    print("x is not found.")


middle_index = len(numbers) // 2
print("Middle element:", numbers[middle_index])

