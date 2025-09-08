from tkinter import *
top=Tk()
def red():
    top.configure(bg="red")
def blue():
    top.configure(bg="blue")
def black():
    top.configure(bg="black")
def green():
    top.configure(bg="green")
B1=Button(top,text="red",bg="red",fg="white",command=red)
B2=Button(top,text="blue",bg="blue",fg="white",command=blue)
B3=Button(top,text="black",bg="black",fg="white",command=black)
B4=Button(top,text="green",bg="green",fg="white",command=green)
B1.pack()
B2.pack()
B3.pack()
B4.pack()
top.mainloop()