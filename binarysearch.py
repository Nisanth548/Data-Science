numbers=[10,20,30,40,50,60,70,80,90,100]
target=int(input("Enter the target number to search:"))
low=0
high=len(numbers)-1
while low<=high:
    print("Low:",low,"High:",high)
    mid=(low+high)//2
    print("Mid:",mid)
    if numbers[mid]==target:
        print("Target found at index:", mid)
        break
    elif numbers[mid]<target:
        low=mid+1
    else:
        high=mid-1
else:
    print("Target not found in the list.")