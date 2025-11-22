from tkinter import *
def amount(count):
    bill_amount=int(billvar.get())
    tip = bill_amount * (percent/ 100)
    total = bill_amount + tip
    l2.config(text=total)


root=Tk()
root.geometry("555x555")

l1=Label(root,text="Bill amount ")
l1.grid(row=0,column=0)
billvar=StringVar()
e1=Entry(root,textvariable=billvar)
e1.grid(row=0,column=1)

for per in ["5%","10%","15%","20%"]:
    percent=int(per.strip("%"))
    b1=Button(root,text=per,command=lambda:amount(percent))
    b1.grid()
   



l2=Label(root,text="")
l2.grid(row=3, column=1)    













root.mainloop()