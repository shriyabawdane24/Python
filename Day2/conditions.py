# Conditional statements
# if, elif, else syntax
# if condition:
#     # code to execute if condition is True
# elif another_condition:
#     # code to execute if another_condition is True
# else:
#     # code to execute if none of the above conditions are True

number = 10
if number > 5:
    print("Number is greater than 5")
else:
    print("Number is less than 5")

# multiple conditions
if number > 5:
    print("Number is greater than 5")
elif number == 5:
    print("Number is equal to 5")
else:
    print("Number is less than 5")    

# Comparison operators: ==, !=, >, <, >=, <=
# Logical operators: and, or, not
a = 7
b = 10

if a>5 and b<15:
    print("Both conditions are True")
else:
    print("At least one condition is False")

# Nested if statements
a = 4
b = 6
if a>2:
    if b<10:
        print("a and b satisfy the conditions")    
    else:
        print("b does not satisfy the condition")
else:
    print("a does not satisfy the condition")


    