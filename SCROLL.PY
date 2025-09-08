from tkinter import *
root=Tk()
sb=Scrollbar(root)
sb.pack(side=RIGHT,fill=Y)
l=Listbox(root,yscrollcommand=sb.set)
for line in range(30):
    l.insert(END,"This is line number"+str(line))
l.pack(side=LEFT,fill=BOTH)
sb.config(command=l.yview)
mainloop()
