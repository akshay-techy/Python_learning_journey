# *args = allows you t pass multiple non-key argumets
# **kwargs = allows you to pass multiple nkeyword-arguments
#            * unpacking operator
#             1.postional 2.default 3.keyword 4.arbitraray
#/*
def add(*args):
    total = 0
    for arg in args:
        total += arg
    return total

print(add(1,2,3,4,5))

def add(*nums):
    total = 0
    for num in nums:
        total += num
    return total

print(add(1))

###//***
def display_name(*args):
    for arg in args:
        print(arg,end=" ")

display_name("Dr.","Spongebob","Harold","Squarepants","III")

###Kwargs
##it allows you to pass multiple address
def print_address(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}:{value}")

print_address(street="123 fake st.",
              city="Detroit",
              state="Andhra Pradesh",
              zip="12234")

###4$$$₹₹₹₹₹////****
def shipping_label(*args,**kwargs):
    for arg in args:
        print(arg,end=" ")
    print()
    for value in kwargs.values():
        print(value,end=" ")

shipping_label("DR.","SpomgeBob","Sqaurepants","III",
                street="13 fake st.",
                apt ="100",
                city="Detriott",
                state="Andhra Pradesh",
                zip="5421")


###
def shipping_label(*args, **kwargs):
    for arg in args:
        print(arg, end=" ")
    print()

    if "apt" in kwargs:
        print(f"{kwargs.get('street')} {kwargs.get('apt')}")

    elif "pbox" in kwargs:
        print(kwargs.get("street"))
        print(kwargs.get("pbox"))

    else:
        print(kwargs.get("street"))

    print(
        f"{kwargs.get('city')}, "
        f"{kwargs.get('state')}, "
        f"{kwargs.get('zip')}"
    )


shipping_label(
    "Dr.", "AKSHAY", "Sgarepant",
    street="123 fake st.",
    city="Detroit",
    state="ANDHRA PRADESH",
    zip="4567"
)