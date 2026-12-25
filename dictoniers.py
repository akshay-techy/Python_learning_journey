# dictionary = a collection of {key:value} pairs
# ordered and changeable.No duplicates

capitals = {"USA":"WASHINGTON D.C",
            "INDIA":"NEW DELHI",
             "CHINA":"BEJING",
              "RUSSIA":"MOSCOW"}

#print(dir(capitals))
#print(help(capitals))
#print(capitals.get("japan"))

#if capitals.get("USA"):
#    print("that capital exists")
#else:
 #   print("That indiactes capital doesn't exist")

#capitals.update({"GERMANY": "Berlin"})
#capitals.update({"USA":"Detroit"})
#capitals.pop("CHINA")
#capitals.popitem()
#capitals.clear()

#keys = capitals.keys()

#for key in capitals.keys():
 # print(key)

#values = capitals.values()
#for value in capitals.values():
  #  print(value)

items = capitals.items()
for key, value in capitals.items():
    print(f"{key}:{value}")