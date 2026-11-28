print("Python Learning Day 2")

# variables
name = "Shriya"
print("name")
print("Name is:", name) #default separator is space. Array format
print("Name is: " + name)
print("Name is:", name, sep="|") #custom separator

# variables with numbers
print("2 + 2") #prints the string as it is
print(2 + 2) #sums the numbers and prints the result

#execution flow is from top to bottom. So, if we try to print a variable before it is defined, it will throw an error.
# print(location)
# location = "New York"

# f-strings
# f-string allows to embed expressions inside string literals, using curly braces {}. It is a more readable and concise way to format strings in Python.
print(f"Name is: {name}") 

print(name.upper()) #converts the string to uppercase
print(name.lower()) #converts the string to lowercase

serversNames="server01|server02|server03|server04"
print(f"Type of servers: {type(serversNames)}") #prints the type of the variable, which is a list

servers=serversNames.split(sep="|") #splits the string into a list of strings based on the delimiter "|"
print(f"Type of servers: {type(servers)}") #prints the list of strings
print(servers)

print(servers[0]) #prints the first element of the list
print(servers[-1]) #prints the last element of the list
print(servers[-2])

# variable naming rules
# 1. Variable names can contain letters, numbers and underscores
# 2. case sensitive
# 3. camelCase, PascalCase, snake_case
# camelCase example: myVariableName
# pascalCase example: MyVariableName
# snake_case example: my_variable_name
# 4. cannot start with a number