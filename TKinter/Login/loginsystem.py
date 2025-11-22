from tkinter import *
import tkinter.messagebox as tmsg
from tkinter import filedialog
root=Tk()

def login():
    p=(f"Your UserName is {uservar.get()}")
    q=(f"Your UserName is {passvar.get()}
       
       ")
    tmsg.showinfo("Login Info",p)
    tmsg.showinfo("Login Info",q)



root.title("Login Page ")
root.geometry("290x390")
 
root.resizable(0,0)
l1=Label(root,text="Welcome to login system")
l1.grid(row=0,column=1)

uservar=StringVar()
passvar=StringVar()

l2=Label(root,text="UserName")
l2.grid(row=1,column=0)

user=Entry(root,textvariable=uservar)
user.grid(row=1,column=1)

l3=Label(root,text="Password")
l3.grid(row=2,column=0)

password=Entry(root,textvariable=passvar)
password.grid(row=2,column=1)


login_btn = Button(root, text="Login", command=login)
login_btn.grid(row=3, column=1, pady=10)














root.mainloop()
