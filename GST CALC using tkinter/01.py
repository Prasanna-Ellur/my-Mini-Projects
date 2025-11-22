from tkinter import *
def eighteen():
    value =int(e1.get()) # Get number from Entry
    result = (18 / 100) * value
    total=value+result
    print(total)

root=Tk()
root.geometry("500x400")
root.title("GST Calculator")
f1=Frame(root,bg="red",borderwidth=10)
f1.grid(row=0,column=4)
l1=Label(root,text="WELCOME ",font=("Segoe Print",20,"bold","underline"))
l1.grid(row=0,column=4)
l2=Label(root,text="value")
l2.grid(row=1,column=0)
uservalue=StringVar()
e1=Entry(root,textvariable=uservalue)
e1.grid(row=1,column=1)
Button(root,text="18%",command=eighteen).grid()




















root.mainloop()
