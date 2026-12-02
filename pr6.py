numbers = []
count = int(input("Enter the no of numbers: "))
for i in range(count):
    enter = int(input("Enter numbers: "))
    numbers.append(enter)
print(f"Number list:{numbers}")

largest_num = numbers[0]
for l in numbers:
    if l > largest_num:
        largest_num = l

print(f"largest num:,{largest_num}")