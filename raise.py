try:
    num=int(input("enter the number"))
    if(num<0):
        raise ValueError("this is negative number")
    else:
        print("it is positive number")
except ValueError:
    print(e)