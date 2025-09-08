number=[1,2,3,4,5,6,7,8,9,10]
e=open("even.txt","w")
o=open("odd.txt","w")
for i in number:
    if(i%2==0):
        e.write(str(i))
    else:
        o.write(str(i))