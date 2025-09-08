try:
    a=10/0
    print (a)
except ZeroDivisionError:
    print("a number cannotbe divivded by zero")
else:
    print("no error occure")