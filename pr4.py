# Program 3: Multiplication table

number = int(input("Enter a number: "))
if number % 2 == 0:
    print(f"{number} is even")
else:
    print(f"{number} is odd")
print(f"Multiplication table of {number}:")

for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")