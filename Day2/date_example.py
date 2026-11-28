from datetime import datetime
now = datetime.now()

print(f"{now}") #print current date and time
print(f"{now:%Y-%m-%d %H:%M:%S}.log") #print current date and time in log format
print(f"{now:%d %b %Y}") #print current date in day month year format
print(f"{now:%A}") #print current day of the week

#literal braces
server="web01"
print(f"{{ literal braces }}") #print literal braces
print(f"{{{server}}}") #print server name