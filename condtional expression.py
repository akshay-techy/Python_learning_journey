# conditional expression = A one -line shortcut for the if else staement (ternary operator)
#                          print or assign one of two values based on condition
#                            X if condition else Y

num = -5

print("Postive" if num > 0 else "Negative")

num = 6
#print("Postive" If num > 0 else "Negative")
result = "Even" if num % 2 == 0 else "ODD"

print(result)

num = 5
a = 6
b = 7
age = 25
#print("Postive" if num > 0 else "Negative")
#result = "even if num % 2 == 0 else "Odd"
#max_num = a if a > b else b
#min_num = a if a < b else b
status = "Adult" if age >=18 else "Child"

print(status)
#temperature
temperature = 30

weather = "Hot" if temperature > 20 else "Cold"
print(weather)
##user_role
user_role = "guest"
access_level = "Full Access" if user_role == "admin" else "Limited access"

print(access_level)

