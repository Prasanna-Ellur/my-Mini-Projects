from tkinter import *
from PIL import Image,ImageTk
def hello():
    print("Hello sir ")

def name():
    print("HI Prasanna")


root=Tk()
root.geometry("500x450")
root.minsize(400,500)
root.maxsize(700,600)
root.title("My First Page")


f1=Frame(root,borderwidth=6,relief=SUNKEN)
f1.pack(side=TOP,fill="x")
f1_label=Label(f1,text="WELCOME",font=("calibri", 15 ,"bold"))
f1_label.pack()


img=Image.open("1.jpg")
photo=ImageTk.PhotoImage(img)
photo_label=Label(image=photo)
photo_label.pack(expand=True)


f2=Frame(root,bg="grey",borderwidth=6)
f2.place(relx=0.0,rely=0.0,anchor="nw")
f2_button=Button(f2,text="Home",command=hello)
f2_button.pack()


f3=Frame(root,bg="grey",borderwidth=6)
f3.place(relx=0.0,rely=0.1,anchor="nw")
f3_button=Button(f3,text="Insert",command=name)
f3_button.pack()


f4=Frame(root,bg="grey",borderwidth=6)
f4.place(relx=0.0,rely=0.2,anchor="nw")
f4_button=Button(f4,text="Format")
f4_button.pack()


f5=Frame(root,bg="red",borderwidth=10,relief=RAISED)
f5.pack()
f5_label=Label(f5,text="Thank you",font=("Comic Sans MS", 24, "bold")
)
f5_label.pack(side=BOTTOM)






































root.mainloop()