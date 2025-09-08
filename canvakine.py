from tkinter import*
root=Tk()
root.geometry('300x300')
cv=Canvas(root,width=300,height=300,bg="yellow")
cv.pack()
cv.create_rectangle(20,70,120,180,width=4,fill="aqua")
cv.create_oval(20,70,120,180,width=4,fill="red")
cv.create_arc(20,70,120,100,width=4,fill="purple")
pts=(20,50),(150,200),(260,120)
cv.create.polygon(*pts,width=4,fill ="blue")


