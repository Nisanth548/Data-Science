numbers=[12,14,99,59,40,20,22]
print("Original list:", numbers)
n = len(numbers)
for i in range(n-1):
    min_index = i
    for j in range(i+1, n):
        if numbers[j] < numbers[min_index]:
            min_index = j
    numbers[i], numbers[min_index] = numbers[min_index], numbers[i]
    print("i:", i, "min_index:", min_index, "numbers:", numbers)
print("Sorted list:", numbers)