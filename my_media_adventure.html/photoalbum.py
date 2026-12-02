from tkinter import *
from tkinter import messagebox
from PIL import Image,ImageTk
window = Tk()
window.title("My photo album")
window.geometry("400x420")
Label(window,text = "My photo Album",bg = "purple", fg = "black")
img = Image.open("rocket.png").resize((300,180))
photo = ImageTk.PhotoImage(img)
Label(window,image = photo).pack()
def react():
    messagebox.showinfo("great","you clicked the photo")
Button(window,text = "click to react",bg="white", fg= "black", command=react).pack(pady=5)
def details():
    top = Toplevel(window)
    top.title("Photo details")
    top.geometry("200x120")
    Label(top,text = "date:25/11/2026").pack(pady=10)
    Label(top,text="Description:rocket").pack()

Button(window,text ="See details:", bg="pink", fg="black",command=details).pack(pady=5)
window.mainloop()







