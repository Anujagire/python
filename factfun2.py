def facto(n):
    fact=1
    for i in range(1,n+1):
        fact=fact*i
    print("factorial=",fact)
n=int(input("enter the n"))
facto(n)