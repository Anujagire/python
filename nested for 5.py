#wap to  read a number and print the table upto n 
n=int(input("enter the n"))
for i in range(1,n+1):
    for j in range(1,11):
        print(i*j,end=" ")
    print()