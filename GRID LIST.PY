from tkinter import *
top=Tk()
colours=['red','green','yellow','white']
r=0
for c in colours:
    Label(top,text=c,relief=RIDGE ,width=15).grid(row=r,column=0)
    Entry(top,bg=c, relief=SUNKEN ,width=15).grid(row=r,column=1)
    r=r+1
mainloop()