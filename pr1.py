# Day 1: Python basics through execution

name = input("Enter your name: ")
age = int(input("Enter your age: "))

print(f"Hello, {name}!")

# Types
print(type(name))   # str
print(type(age))    # int

# Condition
if age < 18:
    print("You are a minor.")
elif age < 60:
    print("You are an adult.")
else:
    print("You are a senior citizen.")

# Loop
for i in range(1, 6):
    print(f"Day {i}: Keep coding!")