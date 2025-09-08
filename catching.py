try:
    num=[2,4,6,8]
    print(num[5])
except ZeroDivisionError:
    print("denomenator cannot be divivded by zero")
except IndexError:
    print("List index out of range")