# Logical operators = used on conditional statements

#                   and = checks two or more condition if true
#                   or  = checks if at leats one condition is True
#                   not = True if condition is False, and vice versa
# using and opeartion
temp = 40

if temp > 0 and temp < 30:
    print("The Temperature is good")
else:
    print("The temperature is bad ")

## using or operation
temp = 20
sunny = True
if temp <=0 or temp >=30:
    print("The temperature is bad")
else:
    print("The temperature is good")

if sunny:
    print("It is sunny outside")
else:
    print("It is sunny outside")