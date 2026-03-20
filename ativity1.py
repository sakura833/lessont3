from tkinter import *
from tkinter import messagebox

root = Tk()
root.title('denomination counter')
root.configure(bg='light blue')
root.geometry('650x400')

label = Label(root, text='Currency Denomination Counter', bg='light blue')
label.place(x=180, y=20)

label1 = Label(root, text='hey user i welcome to denomination counter application',
 bg='light blue')
label1.pack(relx=0.5, y=340, anchor=CENTER)

def msg():
    Msgbox = messagebox.showinfo("alert", "do you want to calculate the denomination count?")
    if Msgbox == 'ok':
        topwin()

button1 = Button(root,
     text="let's get started!", 
     command=msg,
     bg='brown',
     fg='white')
button1.pack(x=260, y=360)

def topwin():
    top = Toplevel(root)
    top.title("currency denomination counter")
    top.configure(bg='gray')
    top.geometry('600x400')

    label.place(x=230, y=50)
    entry.place(x=200, y=80)
    btn.place(x=240, y=120)
    label1.place(x=140, y=170)

    l1.place(x=180, y=200)
    l2.place(x=180, y=230)
    l3.place(x=180, y=260)

    t1.place(x=270, y=200)
    t2.place(x=270, y=230)
    t3.place(x=270, y=260)
