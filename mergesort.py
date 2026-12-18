def merge(left, right):
    result = []

    i = 0
    j = 0

    # Compare elements from both lists
    while i < len(left) and j < len(right):

        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Add remaining elements
    print("result 1:", result)
    result.extend(left[i:])
    print("result 2:", result)
    result.extend(right[j:])

    return result


def merge_sort(numbers):

    # Base case
    if len(numbers) <= 1:
        return numbers

    # Divide
    middle = len(numbers) // 2

    left = numbers[:middle]
    right = numbers[middle:]

    # Sort both halves
    left = merge_sort(left)
    right = merge_sort(right)

    # Merge
    print("merging:", left, right)
    return merge(left, right)


marks = [38, 12, 27, 43, 9, 31, 18, 25]

sorted_marks = merge_sort(marks)

print(sorted_marks)