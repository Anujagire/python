try:
    a=int(input("enter the number"))
except ValueError:
    print("input is not a integer value")
else:
    print("squre of number=",a*a)
finally:
    print(" i am always here")
    
