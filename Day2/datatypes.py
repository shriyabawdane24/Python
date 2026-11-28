# Data types
# 1. string - text inside the quotes <str>
# 2. int - whole numbers <int>
# 3. float - decimal numbers <float>
# 4. boolean - True or False <bool>

name = "Shriya" 
pincode = 400708
height = 5.6
is_student = False

print(f"Type of name: {type(name)} and value is {name}")
print(f"Type of pincode: {type(pincode)} and value is {pincode}")
print(f"Type of height: {type(height)} and value is {height}")
print(f"Type of is_student: {type(is_student)} and value is {is_student}")

# Type conversion
str_pincode = "400708"
print(f"str_pincode type is {type(str_pincode)}")
int_pincode = int(str_pincode)
print(f"int_pincode type is {type(int_pincode)}")

str_is_pureair = "True"
bool_is_pureair = bool(str_is_pureair)
print(f"str_is_pureair is converted to {type(bool_is_pureair)} and the value is {bool_is_pureair}") # easier way to print

print("str_is_pureair is converted to {} and the value is {}".format(type(bool_is_pureair), bool_is_pureair))

size = 123456789
cpu = 72.234356576
disk = 80
serverName = "web01"

print(f"size of the disk is {size:,}") # thousand separator
print(f"cpu usage is {cpu:.2f}") # 2 decimal places

# padding numbers
print(f"{3:02d}") # 2 digit number with leading zeros
print(f"{3:02d}:{8:03d}") # 2 digit number with leading zeros and 3 digit number with leading zeros

# print output in tabular format
# < left align, > right align, ^ center align

print(f"{serverName}|{disk}")
print(f"{"server":>10}|{"disk":^6}|")
print(f"{serverName:>10}|{disk:^5}|")

serverColumn="server"
diskColumn="disk"

print(f"**************server details**************")
print(f"{serverColumn:<10}|{diskColumn:^5}|")
print(f"{serverName:<10}|{disk:^5}|")

print(f"{cpu:>8.1f}")