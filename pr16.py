number = int(input("Enter the number: "))
if number < 0:
    print("Negative")
elif number > 0:
    print("Positive")
elif number == 0:
    print("Zero")

if number % 2 == 0  and number % 5 ==0:
    print(f"It is even and Divisble by 5: {number}")