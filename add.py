from tkinter import *
def addition():
    a=int(e1.get())
    b=int(e2.get())
    c=a+b
    e3.insert(0,c)
    def sub():
    a=int(e1.get())
    b=int(e2.get())
    c=a-b
    e3.insert(0,c)
    def multi():
    a=int(e1.get())
    b=int(e2.get())
    c=a*b
    e3.insert(0,c)
    def div():
    a=int(e1.get())
    b=int(e2.get())
    c=a/b
    e3.insert(0,c)
top=Tk()
top.geometry("300x200")
a=Label(top,text="a:",)
a.grid(row=0)
b=Label(top,text="b:")
b.grid(row=0)
c=Label(top,text="result")
c.grid(row=0)
b1=Button (top,text="add",activebackground="purple",activeforeground="blue",command=addition)
b1.place(x=130,y=140)
b2=Button (top,text="sub",activebackground="purple",activeforeground="blue",command=sub)
b2.place(x=130,y=140)
b3=Button (top,text="multi",activebackground="purple",activeforeground="blue",command=multi)
b3.place(x=130,y=140)
b4=Button (top,text="div",activebackground="purple",activeforeground="blue",command=div)
b4.place(x=130,y=140)
e1=Entry(top)
e1.place(x=40,y=50)
e2=Entry(top)
e2.place(x=40,y=73)
e3=Entry(top)
e3.place(x=40,y=97)
top.mainloop()
