from tkinter import *
from tkinter import filedialog,messagebox

def new_file():
    text.delete(1.0,END)

def open_file():
    file_path=filedialog.askopenfilename(defaultextension=".txt",filetypes=[("Text Editor ","*.txt")])
    if file_path:
        with open(file_path,"r") as file:
            text.delete(1.0,END)
            text.insert(END,file.read())

def save_file():
    file_path=filedialog.asksaveasfilename(defaultextension=".txt",filetypes=[("Text Editor ","*.txt")])
    if file_path:
        with open(file_path,"w") as file:
            file.write(text.get(1.0,END))
            messagebox.showinfo("Info","The file is saved Successfully")
root= Tk()
root.geometry("555x555")
menu=Menu(root)
file_menu=Menu(menu) 
file_menu.add_command(label="New file",command=new_file)
file_menu.add_command(label="Open File",command=open_file)
file_menu.add_command(label="Save",command=save_file)
file_menu.add_command(label="Exit",command=root.quit)

menu.add_cascade(label="File", menu=file_menu)
root.config(menu=menu)

v_scrollbar=Scrollbar(root)
v_scrollbar.pack(side=RIGHT,fill=Y)
h_scrollbar=Scrollbar(root,orient=HORIZONTAL)
h_scrollbar.pack(side=BOTTOM,fill=X)
text=Text(root,yscrollcommand=v_scrollbar.set,xscrollcommand=h_scrollbar.set)
text.pack(side=LEFT, fill=BOTH, expand=True)
v_scrollbar.config(command=text.yview)
h_scrollbar.config(command=XView)
root.mainloop()