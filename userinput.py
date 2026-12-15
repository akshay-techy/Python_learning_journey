
name = input("Enter your name:")
age = float( input("Enter your  age:"))
age = age + 1
print(f"Hello{name}")
print(f"You are {age} years old")

# practice programme

adjective1 = input("Enter an adjectiive:")
noun       =input("Enter a noun:")
adjective2  =input("Enter an adjective:")
verb      =input("Enter an verb:")
adjective3 =input("Enter an adjective:")

print(f"Today I went to a {adjective1} zoo")
print(f"In an exibit,I saw {noun}")
print(f"{noun} was {adjective2} and {verb}ing")
print(f"I was {adjective3}")

#area CALC
length = float(input("Enter the length of a raectangle:"))
width  = float(input("Enter the width of a reactangle:"))
height = float(input("Enter the height of a raectangle:"))

volume = length * width * height

print(f"The volume is: {volume}cm^3")

#3 shopping cart
item =str(input("What item would you like to buy?:") )
price =float(input("What is the price:"))
quantity=int(input("how many would you like?:"))

total = price * quantity

print(f"You have bought{quantity} X {item}/s")
print(f"Your total is: ${total}")