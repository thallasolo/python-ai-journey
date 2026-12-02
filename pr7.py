numbers = []
count = int(input("Enter the no of numbers:"))
for i in range(count):
    new = int(input("Enter the numbers: "))
    numbers.append(new)
even = []
odd = []
print(f"Numbers: ",numbers)
count_even = 0
count_odd = 0
for check in numbers:
    if check % 2 == 0:
     count_even += 1
     even.append(check)
    else:
      count_odd += 1
      odd.append(check)
print(f"Even count: {count_even}")
print(f"Odd count: {count_odd}")
print(odd)
print(even)