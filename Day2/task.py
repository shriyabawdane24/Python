# Task1 - take input from user as name and print message as "Hello Shriya, Welcome to Python Learning - Day2"
username = input("Enter your name: ")
print(f"Hello {username}, Welcome to Python Learning - Day2")


# Task2 - Calculator to take inputs from user and perform addition, subtraction, multiplication and division of two numbers and handle division by zero error
print("Calculator")
firstNumber = int(input("Enter first number: "))
secondNumber = int(input("Enter second number: "))

addition = firstNumber + secondNumber
print(f"Addition of {firstNumber} and {secondNumber} is: {addition}")

subtraction = firstNumber - secondNumber
print(f"Subtraction of {firstNumber} and {secondNumber} is: {subtraction}")

multiplication = firstNumber * secondNumber
print(f"Multiplication of {firstNumber} and {secondNumber} is: {multiplication}")

division = firstNumber / secondNumber
print(f"Division of {firstNumber} and {secondNumber} is: {division}")
if secondNumber == 0:
    print("Division by zero is not allowed")


# Task3 - take 2 number inputs from user, check if they are equal, find greater one and check if either of them is 0
print("Check if two numbers are equal, find greater one and check if either of them is 0")
fno = input("Enter first number: ")
sno = input("Enter second number: ")

if fno == sno:
    print(f"{fno} and {sno} are equal")
elif fno > sno:
    print(f"{fno} is greater than {sno}")
else:
    print(f"{sno} is greater than {fno}")