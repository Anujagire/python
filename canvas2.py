from tkinter import*
root=Tk()
root.geometry('300x300')
cv=Canvas(root,width=300,height=300,bg="yellow")
cv.pack()
#cv.create_line(20,50,150,200)
#cv.create_line(150,200,260,120)
#cv.create_line(260,120,20,50)
cv.create.polygon(*pts,width=4,fill ="blue")
