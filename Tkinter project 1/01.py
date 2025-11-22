from tkinter import *
def show():
    print(Name.get())
    print(Email.get())
    print(Messag.get())
    message_1.config(text="Form submitted successfully!")

    
root=Tk()
root.geometry("500x500")
root.title("Contact Us")

Name=Label(root,text="Name")
Email=Label(root,text="Email")
Messag=Label(root,text="Message")

Name.grid(row=0, column=0, padx=10, pady=5)
Email.grid(row=1, column=0, padx=10, pady=5)
Messag.grid(row=2, column=0, padx=10, pady=5)

Name=StringVar()
Email=StringVar()
Messag=StringVar()

name_entry=Entry(root,textvariable=Name)
email_entry=Entry(root,textvariable=Email)
message_entry=Entry(root,textvariable=Messag)

name_entry.grid(row=0, column=1, padx=10, pady=5)
email_entry.grid(row=1, column=1, padx=10, pady=5)
message_entry.grid(row=2, column=1, padx=10, pady=5)

Button(text="Submit",command=show).grid()
message_1=Label(text="")
message_1.grid()
root.mainloop()