#Iterables = An object/collection that can return its elements one at a time,
#            allowing it be iterated over in a loop

numbers = [1,2,3,4,5]

for  number  in reversed(numbers):
    print(number,end= "-")

###tuples are also iterable
numbers = (1,2,3,4,5)

for number in reversed(numbers):
    print(number,end=" $")

###SET
fruits = {"apple","orange","banana","coconut"}

for fruit in fruits:
    print(fruit)
 ##sets objects are not revresed so its good not to choose set revsred

name = "Bro Code"

for character in name:
    print(character,end="   ")

my_dictionary ={"A":1,"B":2,"C":3}

for key,value in my_dictionary.items():
    print(f"{key}={value}")