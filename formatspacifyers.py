#Format specifiers = {value:flags} format a value based on what flags are inserted
#
# .(number)f = round to that many decimal places (fixed point)
#:(number) = allocate that many spaces
# :03 = allocate and zero pad that many spaces
# :< = left justify
#:> = right justify
# :^ = center align
# :+=use a plus sign to indicate positive value
# : = = place a sign to leftmost position
# : = insert a space before positive numbers
# :, = comma separator

#####
price1 = 3.14159
price2 = -987.65
price3 = 12.34

print(f"Price is ₹ {price1:.1f}")
print(f"Price is ₹ {price2:.2f}")
print(f"Price is ₹{price3:.3f}")

##
print(f"Price is ₹ {price1:10}")
print(f"Price is ₹ {price2:10}")
print(f"Price is ₹ {price3:10}")

#
print(f"price is ₹ {price1:0010}")
print(f"Price is ₹ {price2:0010}")
print(f"Price is ₹ {price3:0010}")

###
print(f"price is ₹ {price1:<10}")
print(f"price is ₹ {price2:<10}")
print(f"Price is ₹ {price3:<10}")

####
print(f"price is ₹ {price1:>10}")
print(f"price is ₹ {price2:>10}")
print(f"price is ₹ {price3:>10}")

###
print(f"price is ₹{price1:^10}")
print(f"price is ₹{price2:^10}")
print(f"price is {price3:^10}")

####
print(f"price is ₹{price1:+10}")
print(f"price is ₹{price2:+10}")
print(f"price is ₹{price3:+10}")

####
print(f"price is ₹{price1:,}")
print(f"price is ₹ {price2:,}")
print(f"price is ₹{price3:,}")