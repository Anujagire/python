from tkinter import *
from tkinter import messagebox
top=Tk()
top.geometry('300x300')
def display():
    messagebox.showinfo("hello python","hello world")
B=Button(top,text="Hello",command=display)
B.pack()
top.mainloop()
