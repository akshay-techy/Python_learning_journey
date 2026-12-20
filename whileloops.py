# while loop = ecexute some code While some condtion remsians true

name  = input("Enter your name ")

while name == "":
    print("You did not enter your name")
    name = input("Enter your name:")

print(f"Hello{name}")


###Users age
age = int(input("enter your age:"))

while age < 0:
     print("Age can't be negative")
     age = int(input("Enter your age:"))

print(f"You are{age} years old")
##example3

food = input("Enter a food you like (q to quit):")

while not food=="q":
    print(f"You like{food}")
    food = input("Enter another food you like (q to quit):")

print("bye")

##
num = int(input("enter a # between 1 -10:"))

while num < 1  or num > 10:
    print(f"{num} is not vslid")
    num = int(input("Enter a # between 1 - 10:"))

print(f"Your number is{num}")aks