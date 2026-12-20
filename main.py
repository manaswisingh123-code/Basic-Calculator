import tkinter as tk

# Function to update the display
def click(value):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(tk.END, current + str(value))

# Function to clear the display
def clear():
    entry.delete(0, tk.END)

# Function to calculate the result
def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

# Create window
root = tk.Tk()
root.title("Basic Calculator")
root.geometry("320x450")
root.resizable(True, False)

# Entry widget
#widget means a component of the GUI, in this case, it is an entry widget that allows the user to input text. The entry widget is created using the tk.Entry() function and is configured with a font, justification, and border width. The entry widget is then placed in the window using the grid() method, which specifies its position in the grid layout of the window.
entry = tk.Entry(
    root,
    font=("Arial", 20),
    justify="right",
    bd=10
)
entry.grid(row=0, column=0, columnspan=4, pady=10, padx=10) # entry.grid is used to place the entry widget in the window, row and column are used to specify the position of the widget in the grid, columnspan is used to specify how many columns the widget should span, pady and padx are used to add padding around the widget

# Buttons
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3),
]

for (text, row, col) in buttons:
    if text == '=':
        button = tk.Button(
            root,
            text=text,
            width=8,
            height=3,
            command=calculate
        )
    else:
        button = tk.Button(
            root,
            text=text,
            width=8,
            height=3,
            command=lambda t=text: click(t)
        )

    button.grid(row=row, column=col, padx=5, pady=5)

# Clear button
clear_button = tk.Button(
    root,
    text="C",
    width=35,
    height=2,
    command=clear
)
clear_button.grid(row=5, column=0, columnspan=4, padx=5, pady=5)

# Run the application
root.mainloop()