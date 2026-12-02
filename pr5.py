set = []
count = int(input("Enter the no of students: "))
for i in range(count):
    marks = int(input("Enter th marks: "))
    set.append(marks)

print(set)
total = 0
for mark in set:
    total += mark
print(total)
average = total / len(set)
print(f"{average:.2f}")

if average >= 90:
    print("Grade A+")
elif average >= 80:
    print("Grade A")
elif average >= 70:
    print("Grade B")
elif average >= 60:
    print("Grade C")
else:
    print("Csn do better next time ")
