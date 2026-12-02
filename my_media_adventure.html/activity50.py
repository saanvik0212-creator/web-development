from tkinter import *

from tkinter import messagebox

from PIL import Image, ImageTk

window = Tk()

window.title("MY denomination calculator")
window.geometry("400x320")

l1 = Label(window, text="denomination calculator", fg="black", bg="lightblue").pack()
entry = Entry(window).pack()

l2=Label(window,text="2000").pack()
l3=Label(window,text="500").pack()
l4=Label(window,text="100").pack()

t1 = Entry(window).pack()
t2 = Entry(window).pack()
t3 = Entry(window).pack()

def calculator():
    global amount
    amount = int(entry.get())
    note2000 = amount // 2000
    amount %=2000
    note500 = amount // 500
    amount %=500
    note100 = amount // 100
    amount %=100
    t1.insert(END,str(note2000))
    t2.insert(END,str(note500))
    t3.insert(END,str(note100))


btn_mss=Button(window,text="calculator",command=calculator,fg="black",bg="lightyellow").pack()

window.mainloop()