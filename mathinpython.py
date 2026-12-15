
friends = 10

##friends = friends +1

##friends +=1

##friends = friends -2
##friends -= 2

##friends = friends *3
##friends *= 3

##friends = friends / 2
##friends /=2

##friends **=2
remainder = friends % 3

print(remainder)

#numerical functions

x = 3.14
y = 4
z = 5

#result = round(x)
result = abs(y)
result = pow(4,3)

print(result)
## Using Max programme
#result = round(x)
#result = abs(y)
#result = pow(4,3)
result = max(x,y,z)
result = max(x,y,z)

print(result)
#minumum value between the three values
result = min(x,y,z)
print(result)

#import the math import math
import math

#print(math.pi)
#print(math.e)
result = math.sqrt(x)
result = math.ceil(x)
result = math.floor(x)

print(result)
##radius of the circle
import math

radius = float(input("Enter the radius of a circle:"))

circumfernece = 2 * math.pi * radius

print(f"The circumfernece is: {round(circumfernece,2)}cm")

#import math using area of the circle
import math
radius = float(input("enetr the radius of a circle:"))

area = math.pi* pow(radius,2)

print(f"The area of the circle is: {area}cm^2")

##Hypotunse of the right angle triangle
import math

a = float(input("Enter side A:"))
b = float(input("Enter side B:"))

c = math.sqrt(pow(a,2)) + pow(b,2)

print(f"Side C ={c}")
