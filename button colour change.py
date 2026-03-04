import tkinter as tk


def change_color():
    # List of colors to cycle through
    colors = ["red", "blue", "green", "yellow", "purple", "orange", "pink", "cyan"]

    # Get current color
    current_color = button.cget("bg")

    # Find index of current color and get next color
    if current_color in colors:
        current_index = colors.index(current_color)
        next_index = (current_index + 1) % len(colors)
        next_color = colors[next_index]
    else:
        next_color = colors[0]

    # Change button color
    button.config(bg=next_color)


# Create main window
window = tk.Tk()
window.title("My First GUI APP with FA24-B")
window.geometry("800x600")

# Create button
button = tk.Button(
    window,
    text="Click me to change color",
    command=change_color,
    bg="red",  # Initial color
    fg="white",  # Text color
    font=("Arial", 14),
    padx=20,
    pady=10
)
button.pack(pady=50)

# Create entry widget (optional)
entry = tk.Entry(window, width=30, font=("Arial", 12))
entry.pack()
entry.insert(0, "Type something here...")

# Start the GUI
window.mainloop()