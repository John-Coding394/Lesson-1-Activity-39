from tkinter import *
from tkinter import messagebox

root = Tk()
root.geometry("500x500")

def msg():
    messagebox.showwarning("alert!", "Stop! Virus Found.")

def msg1():
    messagebox.showerror("Error", "Error Found Please check code.")

def msg2():
    messagebox.showinfo("Info ", "Display Information.")

def msg3():
    messagebox.askquestion("Exit", "Are you sure you want to exit?")

button1 = Button(root, text="Scan for virus", command=msg)
button1.place(x=40, y=50)

button2 = Button(root, text="Error Message ", command=msg1)
button2.place(x=40, y=100)

button3 = Button(root, text="Show Info", command=msg2)
button3.place(x=40, y=150)

button4 = Button(root, text="Ask Question", command=msg3)
button4.place(x=40, y=200)

root.mainloop()