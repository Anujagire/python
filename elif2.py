#wap to read acharecter and check it is chareacter of or special symbol or digit
char=int (input("enter the char"))
if((ch>='A' and ch<'Z')or(ch>='a' and ch<='z'))
    print("it is charecter")
elif(ch>='0'andch<='9'):
    print("it is digit")
else:
    print("it is special symbol")
