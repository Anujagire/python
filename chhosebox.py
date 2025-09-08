from tkinter import ttk
from tkinter import *
win=Tk()
win.title("python GUI app")
ttk.Label(win,text="choose the color:").grid(coloumn=0,row=0)
def click():
    action.configure(text="chosen color is :"+numberChosen.get())
action=ttk.Button(win,text="click",Command="click")
action.grid(column=1,row=1)
number =tk.StringVar()
numberChosen=ttk.Combobox(win,width=12,textvariable=number)
numberChosen['value']=("red","blue","green")
numberChosen.grid(column=0,row=1)
numberChosen.current()
win.mainloop()
