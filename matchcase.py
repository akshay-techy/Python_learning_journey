## Match-case statement (switch) :An alternative to using many 'elif' statements
#                               Executive some code if a value matches a 'case'
##                              Benefits: Cleaner an syntax is mo readable

def day_of_week(day):
    if day  == 1:
        return "It is sunday"
    elif day == 2:
        return "It is Monday"
    elif day ==3:
        return "It isTuesday"
    elif day ==4:
        return "It is wednesday"
    elif day ==5:
        return "It is Thursday"
    elif day == 6:
        return "It is friday"
    elif day == 7:
        return "It is Saturday"
    else:
        return "Not a valid day"

print(day_of_week(2))
#
def is_weekend (day):
    match day:
        case "Saturday" | "Sunday":
            return  True
        case "Monday"| "tuesday"| "wednesday"|"Thursday"|"friday":
            return False
        case _:
            return False

print(is_weekend("pizza"))