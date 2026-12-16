# if = Do some code only IF some condition is True
#           Else do something else

age = int(input("Enter your age"))
if   age >=100:
    print("You are too old to sign up")
elif age >=18:
    print("You are now signed up!")

elif  age >= 100:
    print("You are too old to sign up")
elif age <0:
    print("You havent been born yet! ")
else:
    print("You must be 18+ to sign up!")
##
response = input("Would you like food? (Y/N):")

if response == "Y":
    print("Have some food!")
else:
    print("No Food for you!")

##
name = input("Enyter your name:")

if name =="":
    print("You did not type in your name!")
else:
    print(f"Hello{name}")