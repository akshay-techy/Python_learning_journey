#indexing = accessing elements of a sequence using [] (indexing operation)
#          [start :end :step]

credit_number = "1234-5678-9012-3456"

print(credit_number[0])
print(credit_number[:4])

credit_number = "1234-5678--9012-3456"
print(credit_number[5:9])
###
credit_number ="1234-5678--9012-3456"
print(credit_number[5:])
###
credit_number ="1234-5678--9012-3456"
print(credit_number[-1])
##
credit_number ="1234-5678--90012-3456"
print(credit_number[::3])

credit_number ="1234-5678-90012-3456"
last_digits = credit_number[-4:]
print(f"XXXX-XXXX-XXXX-{last_digits}")