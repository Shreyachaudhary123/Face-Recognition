import tkinter as tk
from tkinter import messagebox

# Create the main window
window = tk.Tk()
# Define the button's callback function
def clicked():
    messagebox.showinfo('Button', 'Button was clicked!')

# Create the button
button = tk.Button(window, text='Click me!', command=clicked)
button.pack()


# Run the main loop
window.mainloop()
