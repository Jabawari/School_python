# the user us being asked to enter a number
first = int(input("Enter the first number: "))
# the user is being asked to enter a second number
sec = int(input("Enter the second number: "))

# if the first number is less than the second number
if first < sec:
    print(f"{first} is less than {sec}")

# if the first number is equal to the second number
elif first == sec:
    print(f" {first} is equal to {sec} ")

# if the first number is greater than the second number
elif first > sec:
    print(f"{first} is greater than {sec}")