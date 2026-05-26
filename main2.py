#Login app using list method
from tkinter import *

root = Tk()
root.title("App Login")
root.geometry("400x400")

frame = Frame(master=root, height=200, width=360, bg='yellow')

lbl1 = Label(frame, text="Full Name", bg = 'limegreen', width=12)
lbl2 = Label(frame, text="Email Address", bg = 'limegreen', width=12)
lbl3 = Label(frame, text="Password", bg = 'limegreen', width=12)

textbox1 = Entry(frame)
textbox2 = Entry(frame)
textbox3 = Entry(frame, show = "*")

def display():
    name = textbox1.get() 
    greet = "Hey "+name
    message = "\nCongratulations for your new account!"
    textarea.insert(END, greet)
    textarea.insert(END, message)

textarea = Text(bg="orange")

button = Button(text="Create Account", bg = "limegreen", command=display)

frame.place(x=20,y=0)
lbl1.place(x=20, y=20)
textbox1.place(x=150, y=20)
lbl2.place(x=20, y=80)
textbox2.place(x=150, y=80)
lbl3.place(x=20, y=140)
textbox3.place(x=150, y=140)
button.place(x=130, y=210)
textarea.place(y=250)

root.mainloop()