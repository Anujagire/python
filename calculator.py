import tkinter as tk
def calculate():
    first_number=int(first_number_entry.get())
    second_number=int(second_number_entry.get())
    opration=oprator.get()
    if opration=="+":
        result=first_number+second_number
    elif opration=="-":
        result=first_number+second_number
    elif opration=="*":
        result=first_number+second_number
    elif opration=="/":
        result=first_number+second_number
    else:
        print("invalid operator")
    result_Label.confiq(text="result:"+str(result))

a=Label(top,text="a:",)
a.grid(row=0)
b=Label(top,text="b:")
b.grid(row=0)
c=Label(top,text="result")
c.grid(row=0)
b1=Button (top,text="add",activebackground="purple",activeforeground="blue",command=calculate)
b1.place(x=130,y=140)
top.mainloop()
