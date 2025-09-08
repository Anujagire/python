class InvalidAgeException(Exception):
    pass
number=18
try:
    num =int(input("enter the number"))
    if(num<number):
    raise InvalideAgeException()
    else:
    print("you are eligible for vote")
except InvalidAgeException:
        print("you are not eligible for vote")
