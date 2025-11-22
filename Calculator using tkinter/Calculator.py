from tkinter import *
from PIL import Image, ImageTk
first_num=second_num=operator=None

old=None

def click(event):
    global old
    old=result.cget("text")
    new=old+str(event)
    result.config(text=new)

def remove(n):
    current = result.cget("text")
    result.config(text=current[:-1])  # Removes last n characters



def get_operator(op):
        global first_num,operator
        first_num=float(result["text"])
        operator=op
        result.config(text="")

def calculate():
    global first_num, second_num, operator
    second_num=float(result["text"])
   
    if operator == "+":
        result.config(text=first_num + second_num)
    elif operator == "-":
        result.config(text=first_num - second_num)
    elif operator == "*":
        result.config(text=first_num * second_num)
    elif operator == "/":
        if second_num != 0:
            result.config(text=(round(first_num / second_num,2)))
        else:
            result.config(text="Error ")
    else:
        result.config(text="Invalid Operation ")

def clear():
    result.config(text="")


root=Tk()
root.geometry("280x380")
root.resizable(0,0)
root.title("Calculator")

root.configure(background="black")
result=Label(root,text="",bg="black",fg="white",font=("calibri",20,"bold"))
result.grid(row=0,column=0,columnspan=7,padx=10,pady=25)
result.config(font=("Verdana",14),)

b7=Button(root,text=7,bg="#00a65a",fg="white",width=5,height=2,command=lambda: click(7))
b7.grid(row=1,column=0)
b7.config(font=("Verdana",14))

b8=Button(root,text=8,bg="#00a65a",fg="white",width=5,height=2,command=lambda: click(8))
b8.grid(row=1,column=1)
b8.config(font=("Verdana",14))

b9=Button(root,text=9,bg="#00a65a",fg="white",width=5,height=2,command=lambda: click(9))
b9.grid(row=1,column=2)
b9.config(font=("Verdana",14))

b_add=Button(root,text="+",bg="#00a65a",fg="white",width=5,height=2,command=lambda: get_operator("+"))
b_add.grid(row=1,column=3)
b_add.config(font=("Verdana",14))

b4=Button(root,text=4,bg="#00a65a",fg="white",width=5,height=2,command=lambda: click(4))
b4.grid(row=2,column=0)
b4.config(font=("Verdana",14))

b5=Button(root,text=5,bg="#00a65a",fg="white",width=5,height=2,command=lambda: click(5))
b5.grid(row=2,column=1)
b5.config(font=("Verdana",14))

b6=Button(root,text=6,bg="#00a65a",fg="white",width=5,height=2,command=lambda: click(6))
b6.grid(row=2,column=2)
b6.config(font=("Verdana",14))

b_minus=Button(root,text="-",bg="#00a65a",fg="white",width=5,height=2,command=lambda: get_operator("-"))
b_minus.grid(row=2,column=3)
b_minus.config(font=("Verdana",14))

b3=Button(root,text=3,bg="#00a65a",fg="white",width=5,height=2,command=lambda: click(3))
b3.grid(row=3,column=0)
b3.config(font=("Verdana",14))

b2=Button(root,text=2,bg="#00a65a",fg="white",width=5,height=2,command=lambda: click(2))
b2.grid(row=3,column=1)
b2.config(font=("Verdana",14))

b1=Button(root,text=1,bg="#00a65a",fg="white",width=5,height=2,command=lambda: click(1))
b1.grid(row=3,column=2)
b1.config(font=("Verdana",14))

b_mul=Button(root,text="*",bg="#00a65a",fg="white",width=5,height=2,command=lambda: get_operator("*"))
b_mul.grid(row=3,column=3)
b_mul.config(font=("Verdana",14))

b_clear=Button(root,text="C",bg="#00a65a",fg="white",width=5,height=2,command=clear)
b_clear.grid(row=4,column=0)
b_clear.config(font=("Verdana",14))

b_0=Button(root,text=0,bg="#00a65a",fg="white",width=5,height=2,command=lambda: click(0))
b_0.grid(row=4,column=1)
b_0.config(font=("Verdana",14))

b_equal=Button(root,text="=",bg="#00a65a",fg="white",width=5,height=2,command=calculate)
b_equal.grid(row=4,column=2)
b_equal.config(font=("Verdana",14))

b_div=Button(root,text="/",bg="#00a65a",fg="white",width=5,height=2,command=lambda: get_operator("/"))
b_div.grid(row=4,column=3)
b_div.config(font=("Verdana",14))

b_dot=Button(root,text=".",bg="#00a65a",fg="white",width=5,height=2,command=lambda:click("."))
b_dot.grid(row=5,column=2)
b_dot.config(font=("Verdana",14))

icon = Image.open("images.png")
icon = icon.resize((25, 25))
icon_image = ImageTk.PhotoImage(icon)

# Add to button
b_icon = Button(root, image=icon_image, bg="#00a65a", command=lambda: remove("X"))
b_icon.image = icon_image
b_icon.grid(row=5, column=3)
b_icon.config(width=50, height=50)
root.mainloop()