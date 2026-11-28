# Arithmetic operations
x = 3
y = 10
print(x+y)
print(x-y)
print(x*y)
print(y/x)
print(y//x) #floor division - returns integer less than or equal to the result
print(y%x) #modulus - returns the remainder of the division
print(x**3) #exponentiation - returns x raised to the power of 3

# convert seconds to minutes
# split log files to pages
# selected number of logs per enter
# converting bytes to KB, MB, GB, TB
# subnet size

print(f"{12345678:_}") # separates the number with underscores for better readability


print(f"{255:b}") # converts the number to binary
print(f"{255:012b}") # converts the number to binary and pads with leading zeros to make it 12 bits
print(f"{255:x}") # converts the number to hexadecimal
print(f"{255:o}") # converts the number to octal
print(f"{123456789.871:.2e}")
print(f"{1.23e+08:f}") # converts the number to scientific notation with 2 decimal places
