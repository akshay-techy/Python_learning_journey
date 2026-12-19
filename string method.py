
name = input("Enter your Full name:")

result = len(name)
result = name.find("o")

print(result)

name = input("Enter your full name:")

#result = len(name)
#result = name.find("o")
#result = name.rfind("q")
name = name.capitalize()

print(result)

name = input("enter your full name:")

#result = len(name)
#result = name.find("o")
#result = name.nfind("q")
#name = name.capitalsize()
name = name.upper()

print(name)

name = input("enter your full name:")

#result = len(name)
#result = name.find("o")
#result = name.nfind("q")
#name = name.captialsize()
#name = name.lower()
result = name.isdigit()

print(result)

#name = input("enter your full name:")
phone_number = input("Enter your phone#:")
#result = len(name)
#result = name.find("o")
#result = name.nfind("q")
#name = name.captailsize()
#name = name.upper()
#name = name.lower()
#result= name.isdigit()
#result = name.isalpha()
#result=phone_number.count("-")
phone_number = phone_number.replace("-","")

print(phone_number)

#exercise1
#validate user input exercise
#1.username is no more than 12 characters
#2.username must not contain spaces
#3.username must not contain digits

username = input("Enter a username:")


username.find(" ")

if len(username) > 12:
    print("Your username can't be more then 12 cahracters")
elif not username.find(" ")== -1:
    print("Your username can't contain spaces")
elif not username.isalpha():
    print("Your username can't contain number")
else:
    print(f"Welcome{username}")
