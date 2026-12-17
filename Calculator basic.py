# python calculator'

operator = input("Emter an operator(+ - */):")
num1 = input("Enter the 1st number:")
num2 = input("Enter the 2nd number:")

print(num1+num2)

# convert them into float
operator = input("Enter an operator(+ - * /):")
num1 = float(input("Enter the 1sT number:"))
num2 = float(input("Enter the 2Nd number:"))

print(num1+num2 )

operator = input("Enter an operator(+ - * /):")
num1=float(input("Enter the 1st number:"))
num2=float(input("Enter the 2nd Number :"))

if operator =="+":
    result =num1 + num2
    print(result,3)
elif operator =="-":
    result = num1 - num2
    print(result,3)
elif operator =="*":
    result = num1 * num2
    print(result,3)
elif operator =="/":
    result = num1  / num2
    print(result,3)
else:
    print(f"{operator} is not a valid operator")

