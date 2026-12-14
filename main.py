import tkinter as tk
import re
import pymysql

window = tk.Tk()
window.geometry("1024x720")
window.title("Moj Program")
tk.Label(window, text="Hello World!",
         font = ('Arial',20),
         fg = "yellow",
         bg = "black"
         ).pack()
window.configure(background="gray")
def on_click():
    email_pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    if not re.fullmatch(email_pattern, email_entry.get()):
        raise ValueError("Invalid Email Address")

    if email_entry.get() == "admin@admin.com" and password_entry.get() == '123456':
        print("Welcome Admin!")
    else:
        print("Wrong credentials")

def change_theme():
    if window.cget("background") == 'white':
        window.configure(bg = "gray")
    else:
        window.configure(bg = "white")


email_entry = tk.Entry(window,width= 50)
password_entry = tk.Entry(window,width=50)
email_entry.pack(pady = 10)
password_entry.pack()

tk.Button(window,
            text = "Sign up",
            font = ('Arial',20),
            bg = "blue",
            fg = "black",
          command = on_click
          ).pack(pady = 15)


tk.Button(window,
          text = 'Change theme',
          font = ('Arial',20),
          bg = 'white',
          fg = 'black',
          command = change_theme
          ).pack(pady = 15)


window.mainloop()
