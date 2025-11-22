from tkinter import *
import pyshorteners

def shorten():
    try:
        shortener = pyshorteners.Shortener()
        short_url = shortener.tinyurl.short(longvar.get())
        shortvar.set(short_url)
    except Exception as e:
        shortvar.set("Error: Invalid URL or no internet")

root = Tk()
root.title("URL Shortener")
root.geometry("500x250")
root.resizable(False, False)

# Long URL Label
Label(root, text="Enter the Original URL:", font=("Arial", 12)).grid(row=0, column=1, padx=10, pady=10, sticky="w", columnspan=2)

# Long URL Entry
longvar = StringVar()
Entry(root, textvariable=longvar, width=50).grid(row=1, column=1, padx=10, columnspan=2)

# Short URL Label
Label(root, text="Shortened URL:", font=("Arial", 12)).grid(row=2, column=1, padx=10, pady=10, sticky="w", columnspan=2)

# Short URL Entry (Output)
shortvar = StringVar()
Entry(root, textvariable=shortvar, width=50).grid(row=3, column=1, padx=10, columnspan=2)

# Button to Shorten
Button(root, text="Shorten URL", command=shorten, bg="#4CAF50", fg="white", font=("Arial", 11)).grid(row=4, column=0, pady=20, columnspan=2)

root.mainloop()
