from tkinter import *

from tkinter import messagebox

from PIL import Image, ImageTk

window = Tk()

window.title('My Photo Album')

window.geometry('400x420')

title = Label(window, text = "My photo album", bg="purple", fg="white")
title.pack(pady=10)
img_file = Image.open("rocket.png")
img_file = img_file.resize((300,180))
photo = ImageTk.PhotoImage(img_file)
pic = Label(window, image=photo)
pic.pack(pady=5)

def show_message():
    messagebox.showinfo("Great","You clicked the photo")
msg_btn = Button(window,text="Click to react", bg="lightyellow", fg="black", command=show_message)
msg_btn.pack(pady=5)

def show_details():
    top = Toplevel()
    top.title("Photo details")
    top.geometry("200x120")
    info =Label(top,text = "taken on: 17 oct")
    info.pack()
    abc = Label(top, text="location:My garden")
    abc.pack()
    top.mainloop()

btn_1 = Button(window,text = "show details", fg="white", bg="blue", command=show_details)
btn_1.pack()

window.mainloop()


