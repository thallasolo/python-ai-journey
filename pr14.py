correct_user = "admin"
correct_password = "1234"
attempts = 0
logged_in = False

while attempts < 3:
    user = input("Enter your username: ")
    password = input("Enter your password: ")

    if user == correct_user and password == correct_password:
        print("Login successful")
        logged_in = True
        break
    else:
        attempts += 1
        print(f"Invalid credentials. Remaining attempts: {3 - attempts}")

if not logged_in:
    print("Account locked. Please try after some time.")