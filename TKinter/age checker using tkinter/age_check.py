from tkinter import *
def show():
    name=namevar.get()
    age=int(agevar.get())
    if 0<=age<=12:
        category="You are a child "
    elif 13<=age<=19:
        category="Teenager"
    elif 20<=age<=59:
        category="Adult"
    else:
        category="Senior Citizen"

    result.config(text=f"Your name is {name} and category is {category}")   



root=Tk()
root.geometry("250x350")

name=Label(root,text="Name")
name.grid(row=0,column=0)
age =Label(root,text="Age")
age.grid(row=1,column=0)
namevar=StringVar()
agevar=StringVar()
e1=Entry(root,textvariable=namevar)
e1.grid(row=0,column=1)
e2=Entry(root,textvariable=agevar)
e2.grid(row=1,column=1)
Button(root,text="Check category",command=show).grid(row=3,column=3)
result=Label(root,text="")
result.grid(row=3, column=0, columnspan=2, pady=10)











root.mainloop()