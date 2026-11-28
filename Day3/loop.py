"""
for loop - used to iterate over a sequence (list, tuple, dictionary, set, or string)
for variable in range(start, stop, step):
    # code to execute for each iteration
"""

print(range(5)) # prints range(0, 5)

for i in range(5):
    print(i) 

print("Print even numbers from 0 to 10 in 2 steps")
for i in range(0, 10, 2):
    print(i)

for i in range(15, 0, -3):
    print(i)

# Delay
import time
for i in range(0, 30,3):
    print(i)
    time.sleep(2)
print("Done with the loop")

"""
while loop - used to execute a block of code as long as a condition is true
"""
print("Print numbers using while loop")
num1 = 0
num2 = 5
while num1 < num2:
    print(num1)
    num1 = num1 + 1

# monitor website every 2 seconds
while True:
    print("Monitoring website...")
    response = "https://www.mywebsite.com"
    if response != 200:
        print("Website is down!")
    else:
        print("Website is up!")
    # time.sleep(2)