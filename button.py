import tkinter as tk

def botton_click():
    print("botton clicked")
    label.config(bg='yellow')
    button.config(bg='green')
    print("you typed",entry.get())

window=tk.Tk()
window.title("My First GUI APP with FA24-B")
window.geometry("800x600")

button=tk.Button(window, text="click me", command=botton_click)
button.pack()
label = tk.Label(window, text= "Hello, Tkinter!",bg="green", font=("Arial",16))
label.pack()
entry = tk.Entry(window, width=30)
entry.pack()







window.mainloop()