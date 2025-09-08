import tkinter as tk
from tkinter import *
root=Tk()
root.geometry('500x700')
cv=Canvas(root,width=300,height=300,bg="yellow")
cv.pack()
img1=tk.PhotoImage(file='image1.gif')
cv.create_image((10,10),image=img1)
