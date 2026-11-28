def greet():
    print("Hello!")

greet() 


# function with parameters
def greet_user(name):
    print(f"Hello {name}!")

greet_user("Shriya")


def add(a,b):
    print(f"Addition of {a} and {b} is {a+b}")

add(3,4)


def multiply(a,b):
    return a*b

result = multiply(5,4)
print(f"Multiplication of 5 and 4 is {result}")