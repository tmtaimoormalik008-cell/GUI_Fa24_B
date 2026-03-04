import tkinter as tk

window=tk.Tk()

window.title("My First GUI APP with FA24-B")
window.geometry("800x200")
label = tk.Label(window, text= "Hello, Tkinter!",bg="green", font=("Arial",16))
label.pack()



window.mainloop()

