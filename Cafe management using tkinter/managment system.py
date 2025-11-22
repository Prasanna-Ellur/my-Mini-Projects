from tkinter import *
import tkinter.messagebox as tmsg
from PIL import Image,ImageTk


def show():
    selected_items=[]
    for items,var in sel.items():
        if var.get():
            selected_items.append(f"order is : {items}")
    selected_items.append(f"drinks size: {size.get()}")
    selected_items.append(f"Quantity: {quantity.get()}")
    for items, var in soft.items():
        if var.get():
            if items == "Coca-Cola":
                selected_items.append(f"drinks {items} 1")
            elif items == "Pepsi":
                selected_items.append(f"drinks {items} 2")
            elif items == "Sprite":
                selected_items.append(f"drinks {items} 3")
            elif items == "Fanta":
                selected_items.append(f"drinks {items} 4")
            else:
                # Handle unexpected items
                tmsg.showerror("Error", f"Unexpected drink item: {items}")
                return

    listbox.delete(0, END)
    for item in reversed(selected_items):  # insert at top
        listbox.insert(0, item)


def new_file():
    tmsg.showinfo("new","You have created a new file ")        

def exit():
    root.destroy() 
    tmsg.showinfo("Exit","You have deleted a  file ")  
          
            

root=Tk()
root.geometry("555x444")
root.title("Cafe Management")

image=Image.open("1.png")
photo=ImageTk.PhotoImage(image)
label=Label(root,image=photo)
label.pack()


cafe_menu =[    
        "Espresso",
        "Americano",
        "Cappuccino"] 
sel={}
Label(root,text="Enter the items").pack()
for item in cafe_menu:
    var=IntVar()
    Checkbutton(root,text=item, variable=var).pack()
    sel[item]=var
    
soft_drinks = [
    "Coca-Cola",
    "Pepsi",
    "Sprite",
    "Fanta"
]
soft={}
size=StringVar()
size.set("Small")  # Default value for size
Label(root,text="Choose size of the drink").pack()

for sizes in ["Small","Medium","Large"]:
    Radiobutton(root, text=sizes, variable=size, value=sizes).pack()

quantity=Scale(root,from_=0,to=5,orient=HORIZONTAL)
quantity.pack()    


for drink in soft_drinks:

    var=IntVar()
    Checkbutton(root,text=drink,variable=var).pack()
    soft[drink]=var

listbox=Listbox(root)
listbox.pack()

mainmenu=Menu(root)
m1=Menu(mainmenu)
m1.add_command(label="Reset" ,command=new_file)
m1.add_command(label="Quit" ,command=exit)
mainmenu.add_cascade(label="File", menu=m1)
root.config(menu=mainmenu)


Button(root,text="Submit",command=show).pack(anchor="nw")




root.mainloop()    