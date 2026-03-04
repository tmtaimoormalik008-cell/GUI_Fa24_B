import tkinter as tk


root=tk.Tk()
root.title("login window")
root.geometry("400x400")

label_userName=tk.Lable(root,text="User Name")


entry_password=tk.Entry(root,width=20)
entry_password.pack()

