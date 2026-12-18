a = [10, 20, 30, 40, 50, 60, 70]

target = 20

for i in range(len(a)):

    if a[i] == target:
        print("Element found at position", i + 1)
        break

else:
    print("Element not found")