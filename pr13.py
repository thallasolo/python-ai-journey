total = 0
count = int(input("Enter the number of people: "))

for i in range(count):
    age = int(input(f"Enter age of person {i + 1}: "))

    if age < 0 or age > 110:
        print("Invalid age")
    elif age < 5:
        print("Free")
    elif age <= 17:
        print("Ticket price: 50")
        total += 50
    elif age < 60:
        print("Ticket price: 100")
        total += 100
    else:
        print("Free")

print(f"Total collection: {total}")