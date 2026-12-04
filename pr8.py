correct_password = "python123"
attempts = 0
while attempts < 3:
    password = input("Enter password: ")

    if password == correct_password:
        print("Login Sucessful")
        break
    else:
        attempts += 1
        print(f"incorrect password,Try again,Reamining attempts:{3 - attempts}")

    if attempts == 3:
        print("You account is Locked")