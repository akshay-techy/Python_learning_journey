##membership operators=  used to test whthe  vlue or varaiable is found in sequance
##                       (string,list,tuple,se,or dictionary)
##                        1. in
#$$                       2.Not in

word ="APPLE"

letter = input("Guess a letter in the secret word:")

if letter not in word:
    print(f"There is  a{letter}")
else:
    print(f"{letter} was not found")

###
students = {"Spongebob","Patrick","Sandy"}

student = input("Enter the name of a student:")

if student not in students:
    print(f"{student} is a student")
else:
    print(f"{student} is a student")

###
grades ={"Sandy":"A",
         "Squidward":"B",
          "Spongebob":"C",
           "Patrick":"D"}

student = input("Enter the name of a student:")

if student in grades:
    print("{student}'s garde is {grades[student]}")
else:
    print(f"{student} was not found")

email ="akshaytechy@gamail.com"

if "@" in email and "." in email:
    print("Valid email")
else:
    print("Invalid email")



aasdfjkl;lfa;dkskjf;fjasdfkj;akjfa;ksjf;akdjf;akfja;k;jkfsdfkjadfadsdfdjfld;fdsjlkadfjlk;ajkds