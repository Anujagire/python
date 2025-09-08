n=int(input("enter the n"))
sum=0
t=n;
while(n>0):
    mod=n%10
    cube=mod*mod*mod
    sum=sum+cube
    n=n//10
if(t==sum):
    print("no is armstrong")
else:
    print("no is not armstrong")
